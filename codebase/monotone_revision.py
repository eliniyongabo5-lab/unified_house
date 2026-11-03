"""Prespecified monotone slope fusion experiment; never overwrites historical runs.

Four variants, five seeds, one frozen split. All training/selection finishes before
held-out scoring. G/H exclude c and phi from the nuisance encoder and gate, and
use strictly positive context-dependent logit coefficients for those two inputs.
"""
from __future__ import annotations
import copy,hashlib,json,sys
from pathlib import Path
import numpy as np
import torch
import revised_data as rd
import revised_experiments as legacy

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'evaluation/runs/monotone_v1'
SEEDS=(1,2,3,4,5)
VARIANTS={'E_control':(True,False),'F_control':(False,False),
          'G_monotone_shared':(True,True),'H_monotone_independent':(False,True)}
FEATURES=(1,2)


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')


class MonotoneFusion(legacy.Model):
    """Conditional additive slope logits, monotone in standardized c and phi.

    Context may vary freely with other numeric features and fixed missingness
    flags. Context/gate cannot see c or phi. Positive coefficients may depend
    on context: dz/dx_c, dz/dx_phi > 0. The prior must be nondecreasing too.
    """
    def __init__(self,dims,shared):
        context_dims=dict(dims);context_dims['slope']-=2
        super().__init__(context_dims,shared=shared,physics=True,gate=True)
        self.register_buffer('context_indices',torch.tensor([i for i in range(dims['slope']) if i not in FEATURES]))
        self.positive_slopes=torch.nn.Linear(32,2)
        torch.nn.init.zeros_(self.positive_slopes.weight)
        torch.nn.init.constant_(self.positive_slopes.bias,float(np.log(np.expm1(.1))))

    def forward(self,task,x,prior,valid,mean,std):
        if task!='slope':return super().forward(task,x,prior,valid,mean,std)
        context=x.index_select(1,self.context_indices)
        h=self.trunks['shared' if self.shared else task](self.encoders[task](context))
        coefficients=torch.nn.functional.softplus(self.positive_slopes(h))
        z=self.heads[task](h).squeeze(1)+(coefficients*x[:,FEATURES]).sum(1)
        neural=torch.sigmoid(z)
        weight=torch.sigmoid(self.gates[task](h).squeeze(1))*valid
        return neural*(1-weight)+prior*weight,h,weight


def make_model(data,shared,monotone):
    dims={k:t.x.shape[1] for k,t in data.items()}
    return MonotoneFusion(dims,shared) if monotone else legacy.Model(dims,shared,True,True)


def fit(data,arrays,shared,monotone,seed,folder):
    legacy.seed_everything(seed)
    model=make_model(data,shared,monotone)
    optimizer=torch.optim.Adam(model.parameters(),lr=.003)
    best=float('inf');state=None;wait=0;history=[]
    for epoch in range(1,401):
        model.train();optimizer.zero_grad()
        loss=legacy.split_loss(model,data,arrays,'train')
        if not torch.isfinite(loss):raise FloatingPointError('Nonfinite training loss')
        loss.backward();optimizer.step();model.eval()
        with torch.no_grad(): val=float(legacy.split_loss(model,data,arrays,'val'))
        if not np.isfinite(val):raise FloatingPointError('Nonfinite validation loss')
        history.append({'epoch':epoch,'train':float(loss.detach()),'validation':val})
        if val<best-1e-4:
            best=val;state=copy.deepcopy(model.state_dict());wait=0;best_epoch=epoch
        else:wait+=1
        if wait>=40:break
    folder.mkdir(parents=True,exist_ok=True);torch.save(state,folder/'model.pt')
    info={'seed':seed,'shared':shared,'monotone':monotone,'best_epoch':best_epoch,
          'best_validation_loss':best,'trained_epochs':len(history),
          'parameters':sum(p.numel() for p in model.parameters())}
    write(folder/'training.json',info);write(folder/'history.json',history)
    return info


def load(data,shared,monotone,folder):
    model=make_model(data,shared,monotone)
    model.load_state_dict(torch.load(folder/'model.pt',map_location='cpu',weights_only=True))
    model.eval();return model


def grid_check(model,t,arrays):
    """Held-out context grids; diagnostics only, never used for selection.

    Each held-out context is checked at 21x21 observed-range (c,phi) points,
    both with prior disabled and, where available, with valid calibrated prior.
    Missingness flags are held fixed. Independent autograd checks cover the
    fused output, including the prior's input derivatives.
    """
    rows=t.split['test']; raw=t.raw[rows].copy();n=len(rows)
    grids=[np.linspace(np.nanmin(t.raw[t.split['train'],j]),np.nanmax(t.raw[t.split['train'],j]),21) for j in FEATURES]
    cc,pp=np.meshgrid(*grids,indexing='ij');coords=np.column_stack([cc.ravel(),pp.ravel()])
    rawgrid=np.repeat(raw,len(coords),axis=0);rawgrid[:,FEATURES]=np.tile(coords,(n,1))
    x=np.repeat(t.x[rows],len(coords),axis=0)
    for j in FEATURES:x[:,j]=(rawgrid[:,j]-t.feature_mean[j])/t.feature_std[j]
    transforms=legacy.TRANSFORMS['slope']
    fos=rd._fos(rawgrid)
    prior=1/(1+np.exp(-np.clip(transforms['fos_logit_coefficient']*np.log(np.maximum(fos,.01))+transforms['fos_logit_intercept'],-30,30)))
    base_valid=np.repeat(t.prior_valid[rows],len(coords))
    prior=np.where(base_valid,prior,0).astype('float32')
    result={}
    for label,valid in [('prior_disabled',np.zeros(len(x),dtype=bool)),('observed_prior_mask',base_valid)]:
        pred,_,weight=legacy.predict(model,'slope',t,x,prior,valid)
        assert np.isfinite(pred).all() and np.all((pred>=0)&(pred<=1))
        lattice=pred.reshape(n,21,21);weights=weight.reshape(n,21,21)
        comparisons=[np.diff(lattice,axis=1),np.diff(lattice,axis=2)]
        result[label]={'contexts':n,'grid_points_per_context':441,
            'cohesion_comparisons':int(comparisons[0].size),'cohesion_violations':int((comparisons[0]<-1e-6).sum()),
            'friction_comparisons':int(comparisons[1].size),'friction_violations':int((comparisons[1]<-1e-6).sum()),
            'minimum_cohesion_delta':float(comparisons[0].min()),'minimum_friction_delta':float(comparisons[1].min()),
            'maximum_gate_variation':float(np.ptp(weights,axis=(1,2)).max())}
    # Actual held-out covariates, neural-only output; prior monotonicity is checked
    # separately from raw FoS grids and follows from nonnegative calibration.
    xx=torch.tensor(t.x[rows],dtype=torch.float32,requires_grad=True)
    pred,_,_=model('slope',xx,torch.zeros(n),torch.zeros(n),0.,1.)
    grad=torch.autograd.grad(pred.sum(),xx)[0].detach().numpy()[:,FEATURES]
    result['neural_partial_derivatives']={'n':n,'minimum_cohesion':float(grad[:,0].min()),
        'minimum_friction':float(grad[:,1].min()),'negative_derivatives':int((grad < -1e-7).sum())}
    return result


def summarize(records):
    result={}
    for variant in VARIANTS:
        selected=[r for r in records if r['config']==variant];entry={}
        for task in rd.TASKS:
            metrics=selected[0]['tasks'][task]['metrics'];entry[task]={}
            for metric in metrics:
                values=[r['tasks'][task]['metrics'][metric] for r in selected]
                entry[task][metric]={'mean':float(np.mean(values)),'sd':float(np.std(values,ddof=1))}
            entry[task]['diagnostics']={}
            for feature in selected[0]['tasks'][task]['diagnostics']:
                ds=[r['tasks'][task]['diagnostics'][feature] for r in selected]
                count=sum(x['violations'] for x in ds);n=sum(x['n'] for x in ds)
                entry[task]['diagnostics'][feature]={'violations':count,'n':n,'rate':count/n if n else None}
        result[variant]=entry
    paired={}
    for left,right in [('G_monotone_shared','E_control'),('H_monotone_independent','F_control'),('G_monotone_shared','H_monotone_independent')]:
        lv=[r for r in records if r['config']==left];rv=[r for r in records if r['config']==right]
        paired[left+'-'+right]={}
        for task,metric in [('slope','balanced_accuracy'),('rock','rmse'),('settlement','rmse')]:
            values=[a['tasks'][task]['metrics'][metric]-b['tasks'][task]['metrics'][metric] for a,b in zip(lv,rv)]
            paired[left+'-'+right][task]={'metric':metric,'mean':float(np.mean(values)),'sd':float(np.std(values,ddof=1))}
    return {'metrics':result,'paired_differences':paired}


def main():
    torch.set_num_threads(1)
    if OUT.exists():raise FileExistsError('Refusing to overwrite an existing monotone_v1 run')
    data=rd.load_raw();manifest=rd.make_splits(data);transforms=rd.fit_transforms(data)
    legacy.TRANSFORMS=transforms;arrays=legacy.tensors(data)
    if transforms['slope']['fos_logit_coefficient']<0:raise ValueError('Monotone fusion requires nonnegative train-fitted prior calibration')
    original=json.loads((ROOT/'evaluation/runs/benchmark_v3/protocol.json').read_text())['original_results_sha256']
    for path,digest in original.items():assert sha(ROOT/path)==digest
    protocol={'experiment':'monotone_v1','split_seed':42,'seeds':list(SEEDS),'variants':VARIANTS,
        'selection':'minimum aggregate validation loss; min_delta 1e-4; max400 epochs; patience40',
        'architecture':'slope logit=context_head(h)+softplus(positive_slopes(h)) dot standardized(c,phi); h and gate exclude numeric c/phi; fixed missing flags',
        'guarantee':'nondecreasing stable probability in observed c and phi, other covariates/missingness/prior validity held fixed; train-fitted prior slope must be nonnegative',
        'interpretation':'new exploratory structural fix on previously inspected benchmark; not external validation',
        'source_sha256':{str(p.relative_to(ROOT)):sha(p) for p in [Path(__file__),ROOT/'codebase/revised_data.py',ROOT/'codebase/revised_experiments.py']},
        'historical_result_sha256':original}
    write(OUT/'protocol.json',protocol);rd.save_prepared(data,manifest,transforms,OUT/'prepared')
    for name,(shared,monotone) in VARIANTS.items():
        for seed in SEEDS:fit(data,arrays,shared,monotone,seed,OUT/name/f'seed_{seed}')
    # Test evaluation starts only after all twenty fits and checkpoint selections.
    records=[];grids={}
    for name,(shared,monotone) in VARIANTS.items():
        for seed in SEEDS:
            folder=OUT/name/f'seed_{seed}';model=load(data,shared,monotone,folder)
            record=legacy.score(model,data,arrays,name,seed,folder);records.append(record)
            if monotone:
                report=grid_check(model,data['slope'],arrays);grids[f'{name}/seed_{seed}']=report
                for key in ['prior_disabled','observed_prior_mask']:
                    assert report[key]['cohesion_violations']==report[key]['friction_violations']==0
                    assert report[key]['maximum_gate_variation']<1e-6
                assert report['neural_partial_derivatives']['negative_derivatives']==0
    for path,digest in original.items():assert sha(ROOT/path)==digest
    summary=summarize(records);summary['grids']=grids;summary['historical_integrity']='all original result hashes unchanged'
    write(OUT/'summary.json',summary)
    print(json.dumps({name:{t:v[metric] for t,metric in [('slope','balanced_accuracy'),('rock','rmse'),('settlement','rmse')] for v in [entry[t]]} for name,entry in summary['metrics'].items()},indent=2))

if __name__=='__main__':main()
