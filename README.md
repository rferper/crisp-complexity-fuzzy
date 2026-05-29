# crisp-complexity-fuzzy

**Translate any fuzzy classifier into plain IF-THEN rules — and measure how complex it really is.**

Fuzzy classifiers are compact and readable: a rule like *"IF temperature IS High THEN class IS 2"* is easy to write. But for people unfamiliar with fuzzy logic, the overlapping membership functions can make it hard to know exactly where the boundaries are.

This project answers the question: **what crisp (ordinary) rules produce the exact same decisions?** The algorithm takes a trained fuzzy rule base and outputs an equivalent set of crisp rules with axis-aligned rectangular regions — no fuzzy sets needed to evaluate them. As a bonus, counting how many crisp rules are needed gives you an objective **complexity score** you can use to compare different fuzzy classifiers on equal footing.

---

## The idea in pictures

A fuzzy classifier trained on a 3-class dataset can capture diagonal decision boundaries using only 3 rules, one per class:

| Fuzzy classifier (3 rules) | Decision tree (6 leaves) |
|:-:|:-:|
| ![Fuzzy decision boundary](figures/fuzzy_boundary.png) | ![Decision tree boundary](figures/boundaries_tree.png) |

The fuzzy boundary in the upper-left quadrant is diagonal — it cannot be expressed as a single rectangle. The equivalent decision tree needs 6 leaf nodes just to approximate the same split with rectangular cuts.

Running `crisp_rule_miner` on those 3 fuzzy rules produces **6 crisp rules** that cover exactly the same regions:

![Crisp rules extracted from the fuzzy classifier](figures/output.png)

Each black line is a crisp boundary. The crisp description makes explicit something that was hidden in the fuzzy rule base: the diagonal cut is actually two rectangles determined by where the membership functions cross.

---

## What's in this repo

| File | What it does |
|------|-------------|
| `crisp_miner.py` | The core algorithm — converts a fuzzy rule base into crisp rules |
| `notebooks/illustrative_example.ipynb` | Step-by-step walkthrough of the example above (synthetic 2D dataset, 3 fuzzy rules → 6 crisp rules) |
| `notebooks/experiments.ipynb` | Benchmarks on 5 UCI datasets × 4 exFuzzy configurations, comparing against decision trees and RIPPER |
| `datasets/` | The 5 UCI datasets used in the benchmarks |

---

## Setup

```bash
pip install -r requirements.txt
```

Python 3.9+ recommended. The main dependency is [exFuzzy](https://github.com/Fuminides/ex-fuzzy).

---

## Quick start

```python
import ex_fuzzy.fuzzy_sets as fs
import ex_fuzzy.evolutionary_fit as GA
import ex_fuzzy.utils as utils
from crisp_miner import crisp_rule_miner

# Train a fuzzy classifier
partitions = utils.construct_partitions(X, fs.FUZZY_SETS.t1, n_partitions=3)
clf = GA.BaseFuzzyRulesClassifier(nRules=10, linguistic_variables=partitions)
clf.fit(X_train, y_train)

# Extract equivalent crisp rules
crisp_rules = crisp_rule_miner(clf.get_rulebase(), partitions)
```

`crisp_rules` is a list of hyperrectangle-based IF-THEN rules that classify every point identically to the original fuzzy model. `len(crisp_rules)` is the **crisp complexity** of the classifier.

---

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

This work builds on the [exFuzzy](https://github.com/Fuminides/ex-fuzzy) library:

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
