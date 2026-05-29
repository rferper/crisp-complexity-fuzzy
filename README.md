# Crisp complexity of fuzzy classifiers

Code accompanying the paper:

> **Crisp complexity of fuzzy classifiers**  
> Raquel Fernandez-Peralta, Javier Fumanal-Idocin, Javier Andreu-Perez  
> IEEE International Conference on Fuzzy Systems (FUZZ-IEEE), 2025

## What this repo contains

| File | Description |
|------|-------------|
| `crisp_miner.py` | Implementation of Algorithm 1: converts a fuzzy rule-based classifier into an equivalent set of crisp rules |
| `notebooks/illustrative_example.ipynb` | Reproduces Figure 1 and the CRB example (Section IV-A): synthetic 2D dataset, 3 fuzzy rules → 6 crisp rules |
| `notebooks/experiments.ipynb` | Reproduces Table II (Section IV-B): five UCI datasets × four exFuzzy configurations |
| `datasets/` | The five UCI datasets used in the experiments |

## Setup

```bash
pip install -r requirements.txt
```

## Quick start

```python
import ex_fuzzy.fuzzy_sets as fs
import ex_fuzzy.evolutionary_fit as GA
import ex_fuzzy.utils as utils
from crisp_miner import crisp_rule_miner

partitions = utils.construct_partitions(X, fs.FUZZY_SETS.t1, n_partitions=3)
clf = GA.BaseFuzzyRulesClassifier(nRules=10, linguistic_variables=partitions, ...)
clf.fit(X_train, y_train)

crisp_rules = crisp_rule_miner(clf.get_rulebase(), partitions)
```

## Citation

If you use this code, please cite the paper:

```bibtex
@inproceedings{fernandez2025crisp,
  title     = {Crisp complexity of fuzzy classifiers},
  author    = {Fernandez-Peralta, Raquel and Fumanal-Idocin, Javier and Andreu-Perez, Javier},
  booktitle = {IEEE International Conference on Fuzzy Systems (FUZZ-IEEE)},
  year      = {2025}
}
```

This work uses the [exFuzzy](https://github.com/Fuminides/ex-fuzzy) library:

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
