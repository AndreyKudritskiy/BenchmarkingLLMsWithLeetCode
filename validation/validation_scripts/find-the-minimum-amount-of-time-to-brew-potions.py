"""
Validation for LeetCode problem: find-the-minimum-amount-of-time-to-brew-potions (question 3494, Medium)

Usage:
    python3 find-the-minimum-amount-of-time-to-brew-potions.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minTime'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 101 of the CSV's 103 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [76, 90]
TESTS = {
    0: 'assert candidate(skill=[10, 20, 30], mana=[1, 2, 3, 4, 5]) == 490',
    1: 'assert candidate(skill=[3, 2, 1], mana=[6, 5, 4]) == 57',
    2: 'assert candidate(skill=[1, 1, 1], mana=[1, 1, 1]) == 5',
    3: 'assert candidate(skill=[1, 2, 3], mana=[4, 5, 6, 7]) == 78',
    4: 'assert candidate(skill=[5000, 5000], mana=[1, 5000]) == 50005000',
    5: 'assert candidate(skill=[1, 2, 3], mana=[4, 5, 6, 7, 8]) == 102',
    6: 'assert candidate(skill=[1, 5, 2, 4], mana=[5, 1, 4, 2]) == 110',
    7: 'assert candidate(skill=[10, 20, 30], mana=[1, 2, 3, 4, 5]) == 490',
    8: 'assert candidate(skill=[1, 2, 3, 4], mana=[1, 2]) == 21',
    9: 'assert candidate(skill=[5000, 5000, 5000], mana=[5000, 5000, 5000]) == 125000000',
    10: 'assert candidate(skill=[3, 1, 4, 1, 5], mana=[9, 2, 6, 5, 3, 5]) == 275',
    11: 'assert candidate(skill=[2, 3, 4, 5], mana=[1, 2, 3, 4, 5, 6, 7]) == 159',
    12: 'assert candidate(skill=[1, 1, 2, 2, 3, 3], mana=[1, 2, 3, 4, 5, 6]) == 94',
    13: 'assert candidate(skill=[10, 20, 30, 40, 50], mana=[5, 10, 15, 20, 25]) == 4750',
    14: 'assert candidate(skill=[2, 3, 5, 7, 11, 13, 17, 19], mana=[23, 29, 31, 37, 41, 43, 47, 53, 59, 61]) == 9500',
    15: 'assert candidate(skill=[2, 3, 5, 7, 11], mana=[13, 17, 19, 23, 29, 31, 37, 41]) == 2531',
    16: 'assert candidate(skill=[100, 100, 100, 100, 100], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 9500',
    17: 'assert candidate(skill=[5, 5, 5, 5, 5], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 475',
    18: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], mana=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 3375',
    19: 'assert candidate(skill=[4999, 4998, 4997, 4996], mana=[5000, 4999, 4998, 4997, 4996]) == 199820050',
    20: 'assert candidate(skill=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], mana=[10, 20, 30, 40, 50]) == 29500',
    21: 'assert candidate(skill=[100, 200, 300, 400, 500], mana=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 295000',
    22: 'assert candidate(skill=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29], mana=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]) == 4585',
    23: 'assert candidate(skill=[300, 200, 100, 400, 500], mana=[100, 200, 300, 400, 500]) == 1050000',
    24: 'assert candidate(skill=[1, 2, 3, 4, 5, 6], mana=[6, 5, 4, 3, 2, 1]) == 216',
    25: 'assert candidate(skill=[4, 3, 2, 1], mana=[100, 200, 300, 400, 500]) == 9000',
    26: 'assert candidate(skill=[1000, 2000, 3000, 4000, 5000], mana=[1000, 2000, 3000, 4000, 5000]) == 95000000',
    27: 'assert candidate(skill=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], mana=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == 2660',
    28: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], mana=[5000, 5000, 5000, 5000, 5000]) == 475000',
    29: 'assert candidate(skill=[100, 200, 300, 400, 500, 600], mana=[600, 500, 400, 300, 200, 100]) == 2160000',
    30: 'assert candidate(skill=[10, 20, 30, 40, 50], mana=[5, 10, 15, 20, 25, 30]) == 6250',
    31: 'assert candidate(skill=[25, 50, 75, 100, 125, 150, 175, 200, 225, 250], mana=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 1787500',
    32: 'assert candidate(skill=[100, 200, 300], mana=[50, 25, 75, 100]) == 100000',
    33: 'assert candidate(skill=[1, 2, 3, 4, 5], mana=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 2950',
    34: 'assert candidate(skill=[5, 3, 8, 2, 4], mana=[15, 25, 10, 40, 5]) == 1395',
    35: 'assert candidate(skill=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == 1771',
    36: 'assert candidate(skill=[29, 65, 12, 48, 77], mana=[31, 89, 17, 63, 54, 20, 41, 73]) == 54255',
    37: 'assert candidate(skill=[1, 5, 10, 20, 50, 100, 200], mana=[1, 2, 3, 4, 5, 6, 7]) == 5786',
    38: 'assert candidate(skill=[1500, 1500, 1500, 1500], mana=[2500, 2500, 2500, 2500, 2500]) == 30000000',
    39: 'assert candidate(skill=[4000, 3000, 2000, 1000], mana=[1000, 2000, 3000, 4000, 5000]) == 90000000',
    40: 'assert candidate(skill=[100, 200, 300, 400, 500], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 29500',
    41: 'assert candidate(skill=[3, 6, 9, 12], mana=[10, 20, 30, 40, 50]) == 2100',
    42: 'assert candidate(skill=[1, 1, 1, 1, 1], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 95',
    43: 'assert candidate(skill=[1000, 2000, 3000], mana=[500, 1000, 1500, 2000, 2500]) == 24500000',
    44: 'assert candidate(skill=[100, 150, 200, 250, 300], mana=[50, 100, 150, 200, 250, 300, 350]) == 505000',
    45: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], mana=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 7150',
    46: 'assert candidate(skill=[7, 14, 21, 28], mana=[2, 4, 6, 8, 10, 12, 14, 16]) == 2156',
    47: 'assert candidate(skill=[2, 4, 6, 8, 10, 12], mana=[1, 3, 5, 7, 9, 11, 13, 15]) == 908',
    48: 'assert candidate(skill=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], mana=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]) == 17875',
    49: 'assert candidate(skill=[3000, 2500, 2000, 1500], mana=[1000, 1200, 1400, 1600, 1800]) == 31800000',
    50: 'assert candidate(skill=[500, 1000, 1500, 2000], mana=[200, 400, 600, 800, 1000, 1200]) == 9400000',
    51: 'assert candidate(skill=[100, 100, 100, 100, 100], mana=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 140000',
    52: 'assert candidate(skill=[2, 4, 6, 8, 10, 12], mana=[12, 10, 8, 6, 4, 2]) == 864',
    53: 'assert candidate(skill=[100, 200, 150, 50, 250], mana=[50, 75, 100, 125, 150]) == 172500',
    54: 'assert candidate(skill=[2, 4, 6, 8, 10], mana=[1, 3, 5, 7, 9]) == 330',
    55: 'assert candidate(skill=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], mana=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]) == 35750',
    56: 'assert candidate(skill=[4, 2, 6, 5, 1], mana=[9, 3, 7, 8, 2, 10]) == 465',
    57: 'assert candidate(skill=[2, 4, 6, 8, 10], mana=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 120',
    58: 'assert candidate(skill=[5000, 5000, 5000, 5000], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 425000',
    59: 'assert candidate(skill=[1, 3, 2, 4, 5], mana=[2, 1, 3, 4, 5]) == 115',
    60: 'assert candidate(skill=[5, 10, 15, 20, 25], mana=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 1500',
    61: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 715',
    62: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], mana=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 71500',
    63: 'assert candidate(skill=[100, 200, 150, 50], mana=[300, 250, 400, 100, 350]) == 440000',
    64: 'assert candidate(skill=[50, 40, 30, 20, 10], mana=[25, 20, 15, 10, 5]) == 4750',
    65: 'assert candidate(skill=[100, 200, 300, 400], mana=[10, 20, 30, 40, 50, 60]) == 94000',
    66: 'assert candidate(skill=[7, 14, 21, 28, 35], mana=[35, 28, 21, 14, 7]) == 6125',
    67: 'assert candidate(skill=[42, 15, 88, 34, 99, 56], mana=[72, 33, 19, 55, 48, 62, 28]) == 53845',
    68: 'assert candidate(skill=[2500, 1000, 5000, 3000], mana=[5000, 2000, 1000, 3000, 4000]) == 115000000',
    69: 'assert candidate(skill=[500, 1000, 1500, 2000], mana=[500, 1000, 1500, 2000, 2500]) == 17500000',
    70: 'assert candidate(skill=[10, 20, 30, 40, 50], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 2950',
    71: 'assert candidate(skill=[1, 2, 3, 4, 5], mana=[5, 10, 15, 20, 25]) == 475',
    72: 'assert candidate(skill=[3, 7, 5, 2, 8], mana=[4, 6, 2, 9, 1]) == 377',
    73: 'assert candidate(skill=[5, 3, 8, 6, 2], mana=[7, 1, 4, 2, 9, 5, 3]) == 469',
    74: 'assert candidate(skill=[500, 1000, 1500, 2000], mana=[100, 200, 300, 400, 500, 600, 700, 800]) == 7700000',
    75: 'assert candidate(skill=[1000, 2000, 3000, 4000, 5000], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 295000',
    77: 'assert candidate(skill=[10, 15, 20, 25, 30], mana=[35, 40, 45, 50, 55, 60, 65, 70]) == 15050',
    78: 'assert candidate(skill=[100, 200, 300, 400], mana=[5, 10, 15, 20, 25, 30]) == 47000',
    79: 'assert candidate(skill=[1000, 2000, 3000, 4000, 5000], mana=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]) == 6200000',
    80: 'assert candidate(skill=[300, 200, 100], mana=[5, 15, 25, 35, 45, 55]) == 70500',
    81: 'assert candidate(skill=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], mana=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1]) == 3439',
    82: 'assert candidate(skill=[2, 5, 7, 8], mana=[1, 3, 6, 9, 12]) == 341',
    83: 'assert candidate(skill=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], mana=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 715000',
    84: 'assert candidate(skill=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], mana=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 1000',
    85: 'assert candidate(skill=[100, 200, 300, 400], mana=[50, 60, 70, 80, 90]) == 170000',
    86: 'assert candidate(skill=[100, 200, 300, 400, 500], mana=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]) == 147500',
    87: 'assert candidate(skill=[300, 200, 100], mana=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 40500',
    88: 'assert candidate(skill=[3, 7, 2, 8], mana=[6, 4, 9, 1, 5]) == 356',
    89: 'assert candidate(skill=[1, 3, 2, 4], mana=[2, 3, 4, 5]) == 74',
    91: 'assert candidate(skill=[5, 10, 15, 20, 25, 30], mana=[1, 3, 5, 7, 9]) == 1095',
    92: 'assert candidate(skill=[1, 1, 1, 1, 1], mana=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 24',
    93: 'assert candidate(skill=[500, 1000, 1500, 2000, 2500], mana=[250, 500, 750, 1000, 1250]) == 11875000',
    94: 'assert candidate(skill=[3, 6, 9, 12, 15], mana=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 1770',
    95: 'assert candidate(skill=[5000, 4000, 3000, 2000, 1000], mana=[1000, 2000, 3000, 4000, 5000]) == 125000000',
    96: 'assert candidate(skill=[1, 10, 100, 1000, 5000], mana=[1, 10, 100, 1000, 5000]) == 31111111',
    97: 'assert candidate(skill=[4000, 3000, 2000, 1000, 500], mana=[500, 1000, 1500, 2000, 2500, 3000, 3500, 4000, 4500, 5000]) == 142500000',
    98: 'assert candidate(skill=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], mana=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 2660',
    99: 'assert candidate(skill=[3, 5, 7, 9], mana=[2, 4, 6, 8]) == 238',
    100: 'assert candidate(skill=[5000, 1000, 2000, 3000, 4000], mana=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 37500000',
    101: 'assert candidate(skill=[1500, 1500, 1500, 1500], mana=[500, 1000, 1500, 2000, 2500, 3000]) == 29250000',
    102: 'assert candidate(skill=[2, 3, 5, 7, 11], mana=[13, 17, 19, 23, 29, 31, 37]) == 2080',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
