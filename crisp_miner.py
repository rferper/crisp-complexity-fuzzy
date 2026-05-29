"""
Crisp rule miner: converts a fuzzy rule-based classifier into an equivalent
set of crisp (hyperrectangle-based) rules.

Implements Algorithm 1 from:
  R. Fernandez-Peralta, J. Fumanal-Idocin, J. Andreu-Perez,
  "Crisp complexity of fuzzy classifiers", FUZZ-IEEE 2025.
"""

import numpy as np
from itertools import product


def support_rule(r, precomputed_partitions):
    """
    Returns the support of a fuzzy rule as a hyperrectangle (list of [min, max] intervals).

    Assumes trapezoidal fuzzy sets whose first partition is named 'Low' (support extends
    to -inf) and last partition is named 'High' (support extends to +inf).

    :param r: rule antecedent array; r[i] is the linguistic label index for feature i,
              or -1 for don't-care.
    :param precomputed_partitions: list of fuzzyVariable objects, one per feature.
    :return: list of [min, max] float intervals, one per feature.
    """
    S_r = []
    for i, partition in enumerate(precomputed_partitions):
        if r[i] != -1:
            fuzzy_set = partition.get_linguistic_variables()[int(r[i])]
            if fuzzy_set.name == 'Low':
                S_r.append([float('-inf'), fuzzy_set.membership_parameters[-1]])
            elif fuzzy_set.name == 'High':
                S_r.append([fuzzy_set.membership_parameters[0], float('inf')])
            else:
                S_r.append([fuzzy_set.membership_parameters[0], fuzzy_set.membership_parameters[-1]])
        else:
            S_r.append([float('-inf'), float('inf')])
    return S_r


def split_hyperrectangles(hyperrectangles):
    """
    Decomposes a set of (possibly overlapping) hyperrectangles into non-overlapping
    sub-regions and records which originals cover each region.

    :param hyperrectangles: list of hyperrectangles, each given as [[a1,b1], ..., [ad,bd]].
    :return: (non_overlapping_rects, overlap_mapping) where overlap_mapping is a dict
             keyed by sub-rectangle (as a tuple of interval tuples) mapping to the list
             of original rectangle indices that fully contain it.
    """
    dimensions = len(hyperrectangles[0])
    unique_coords = [set() for _ in range(dimensions)]

    for rect in hyperrectangles:
        for d in range(dimensions):
            unique_coords[d].add(rect[d][0])
            unique_coords[d].add(rect[d][1])

    sorted_coords = [sorted(coords) for coords in unique_coords]

    sub_intervals = [
        [(sorted_coords[d][i], sorted_coords[d][i + 1])
         for i in range(len(sorted_coords[d]) - 1)]
        for d in range(dimensions)
    ]

    non_overlapping_rects = []
    overlap_mapping = {}

    for sub_rect in product(*sub_intervals):
        sub_rect_array = np.array(sub_rect)
        overlapping_indices = [
            idx for idx, rect in enumerate(hyperrectangles)
            if np.all(sub_rect_array[:, 0] >= np.array(rect)[:, 0]) and
               np.all(sub_rect_array[:, 1] <= np.array(rect)[:, 1])
        ]
        if overlapping_indices:
            non_overlapping_rects.append(sub_rect)
            overlap_mapping[tuple(tuple(iv) for iv in sub_rect)] = overlapping_indices

    return non_overlapping_rects, overlap_mapping


def crisp_rule_miner(rule_base, precomputed_partitions):
    """
    Converts a fuzzy rule base into an equivalent crisp rule base.

    Implements Algorithm 1 from the paper: computes the compatible regions B_R
    for all non-empty subsets R of the fuzzy rules, then assigns a class to each
    region according to the sufficient-rule criterion.

    Prints a summary of: number of fuzzy rules, crisp (compatible-region) rules,
    hyper-crisp (hyperrectangle) rules, and the theoretical upper bound.

    :param rule_base: rule base returned by fl_classifier.get_rulebase(), must support
                      indexing rule_base[i] to get the antecedent array for class i.
    :param precomputed_partitions: list of fuzzyVariable objects (from utils.construct_partitions).
    :return: list of crisp rule strings.
    """
    C = len(rule_base)

    # Build flat rule list R: each entry is [antecedent..., class_index]
    R = []
    for i in range(C):
        for antecedents in rule_base[i].astype(int):
            R.append(np.append(antecedents, [i]))
    NR = len(R)
    print('Number of fuzzy rules =', NR)

    # Compute support hyperrectangle for each rule
    SR = [support_rule(r, precomputed_partitions) for r in R]

    # Decompose into non-overlapping sub-regions
    non_overlapping_rects, overlap_mapping = split_hyperrectangles(SR)

    # --- Hyper-crisp rules: one rule per non-overlapping sub-rectangle ---
    crisp_rules = []
    NR_hyper_crisp = 0
    for rect, overlaps in overlap_mapping.items():
        rules = [R[i] for i in overlaps]
        classes = [arr[-1] for arr in rules]
        if len(set(classes)) == 1:
            crisp_rules.append(
                'IF X IS IN ' + str(rect) + ' THEN Y IS ' + str(int(rules[0][-1]))
            )
            NR_hyper_crisp += 1
        else:
            for rule in rules:
                crisp_rules.append(
                    'IF X IS IN ' + str(rect) +
                    ' AND RULE ' + str(rule) +
                    ' WINS THEN Y IS ' + str(int(rule[-1]))
                )
                NR_hyper_crisp += 1

    # --- Crisp rules: one rule per compatible region (groups of sub-rectangles) ---
    compatible_regions = list({tuple(v) for v in overlap_mapping.values()})
    NR_nonhyper_crisp = 0
    for s in compatible_regions:
        rules = [R[i] for i in s]
        classes = [arr[-1] for arr in rules]
        NR_nonhyper_crisp += 1 if len(set(classes)) == 1 else len(rules)

    print('Number of crisp rules =', NR_nonhyper_crisp)
    print('Number of hyper-crisp rules =', NR_hyper_crisp)
    print('Upper bound =', NR * (2 ** (NR - 1)))

    return crisp_rules