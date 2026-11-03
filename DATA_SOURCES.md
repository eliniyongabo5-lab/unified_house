# Dataset sources

- **Slope:** Jiang et al., https://www.mdpi.com/2504-2289/10/3/87. The slope dataset comprises 509 records derived from Jiang et al.'s database. The analyses use the supplied CSV, which contains some predictor-value differences from the published table.
- **Intact-rock UCS:** Ferentinou, Mendeley Data, version 1, DOI [10.17632/vk9vs574sk.1](https://data.mendeley.com/datasets/vk9vs574sk/1), CC BY 4.0. Input: `codebase/dataset/Rock_slope_(Hoek_Brown)/ROCK_sc_10.xlsx`.
- **Settlement:** Dappa Precious (Dappa-77), [Settlement-Prediction-with-NN](https://github.com/Dappa-77/Settlement-Prediction-with-NN/tree/42610a751230ddf8599b9a5bdb432c6600bf79f1), commit `42610a751230ddf8599b9a5bdb432c6600bf79f1`. Input: `codebase/dataset/geotechnical_settlement_dataset/geotechnical_settlement_dataset.csv`. The 500-row CSV is byte-for-byte identical to the public file (SHA-256 `8aebf0dcc0d4bed2d00ef890f65db2c93a754767c842c31aede3ccd2cec214af`). The repository does not document whether the records were measured or generated.

Dataset citations and any source-specific terms remain applicable; the code repository's software licence does not confer ownership of third-party datasets. Exact cleaning, exclusions, units, and split definitions are implemented in `codebase/revised_data.py` and described in the manuscript.
