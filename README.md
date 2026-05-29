# Crisp complexity of fuzzy classifiers

Code for the paper:

> **Crisp complexity of fuzzy classifiers**  
> Raquel Fernandez-Peralta, Javier Fumanal-Idocin, Javier Andreu-Perez  
> IEEE International Conference on Fuzzy Systems (FUZZ-IEEE), 2025

## Overview

This repository provides:
- **`crisp_miner.py`** — implementation of Algorithm 1, which converts a fuzzy rule-based
  classifier into an equivalent set of crisp (hyperrectangle-based) rules.
- **`notebooks/illustrative_example.ipynb`** — reproduces Figure 1 and the CRB example
  from Section IV-A (synthetic 2D dataset, 3 fuzzy rules → 6 crisp rules vs. 30-rule decision tree).
- **`notebooks/experiments.ipynb`** — reproduces Table II from Section IV-B (five UCI datasets,
  four exFuzzy configurations).

## Installation

```bash
pip install -r requirements.txt
```

The code uses [exFuzzy 1.5.3](https://github.com/Fuminides/ex-fuzzy) to train the fuzzy classifiers.

## Usage

```python
from crisp_miner import crisp_rule_miner

# fl_classifier is a trained exFuzzy BaseFuzzyRulesClassifier
rule_base = fl_classifier.get_rulebase()
precomputed_partitions = utils.construct_partitions(X, fs.FUZZY_SETS.t1, n_partitions=3)

crisp_rules = crisp_rule_miner(rule_base, precomputed_partitions)
```

See the notebooks for complete working examples.

## Repository structure

```
crisp_miner.py                  ← Algorithm 1
requirements.txt
notebooks/
    illustrative_example.ipynb  ← Section IV-A / Figure 1
    experiments.ipynb           ← Section IV-B / Table II
datasets/
    appendicitis.csv
    iris.csv
    magic.csv
    vehicle.csv
    australian.csv
    download_instructions.md
```

## Citation

If you use this code, please cite:

```bibtex
@inproceedings{fernandez2025crisp,
  title     = {Crisp complexity of fuzzy classifiers},
  author    = {Fernandez-Peralta, Raquel and Fumanal-Idocin, Javier and Andreu-Perez, Javier},
  booktitle = {IEEE International Conference on Fuzzy Systems (FUZZ-IEEE)},
  year      = {2025}
}
```

Please also cite the exFuzzy library:

```bibtex
@article{fumanalex2024,
  title   = {Ex-Fuzzy: A library for symbolic explainable AI through fuzzy logic programming},
  journal = {Neurocomputing},
  pages   = {128048},
  year    = {2024},
  doi     = {10.1016/j.neucom.2024.128048},
  author  = {Fumanal-Idocin, Javier and Andreu-Perez, Javier}
}
```

## License

MIT
