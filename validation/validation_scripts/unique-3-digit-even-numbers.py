"""
Validation for LeetCode problem: unique-3-digit-even-numbers (question 3483, Easy)

Usage:
    python3 unique-3-digit-even-numbers.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().totalNumbers'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 101 of the CSV's 128 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [30, 31, 33, 36, 40, 42, 45, 52, 54, 55, 58, 60, 62, 63, 65, 66, 75, 84, 90, 96, 101, 107, 108, 113, 120, 121, 123]
TESTS = {
    0: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 0',
    1: 'assert candidate(digits=[8, 8, 8, 8, 8, 8, 8, 8, 8, 8]) == 1',
    2: 'assert candidate(digits=[6, 6, 6]) == 1',
    3: 'assert candidate(digits=[1, 3, 5]) == 0',
    4: 'assert candidate(digits=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 1',
    5: 'assert candidate(digits=[1, 0, 2, 3, 5, 7, 9]) == 55',
    6: 'assert candidate(digits=[9, 9, 9, 9, 9, 9, 9, 9, 9, 9]) == 0',
    7: 'assert candidate(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]) == 328',
    8: 'assert candidate(digits=[0, 0, 0]) == 0',
    9: 'assert candidate(digits=[2, 0, 0, 2]) == 3',
    10: 'assert candidate(digits=[1, 2, 3]) == 2',
    11: 'assert candidate(digits=[2, 2, 2, 2]) == 1',
    12: 'assert candidate(digits=[2, 1, 3, 4, 2, 4, 2, 4, 2, 2]) == 28',
    13: 'assert candidate(digits=[2, 2, 0, 0, 2, 2]) == 4',
    14: 'assert candidate(digits=[0, 2, 2]) == 2',
    15: 'assert candidate(digits=[0, 1, 3, 5, 7, 9]) == 20',
    16: 'assert candidate(digits=[8, 6, 8, 6, 8, 6, 8, 6, 8, 6]) == 8',
    17: 'assert candidate(digits=[2, 4, 6, 8, 0]) == 48',
    18: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 0]) == 1',
    19: 'assert candidate(digits=[8, 0, 7, 4, 9, 3, 0, 3, 0, 9]) == 63',
    20: 'assert candidate(digits=[1, 0, 1, 0, 1, 0]) == 2',
    21: 'assert candidate(digits=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5]) == 48',
    22: 'assert candidate(digits=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == 328',
    23: 'assert candidate(digits=[1, 1, 2, 2, 3, 3]) == 8',
    24: 'assert candidate(digits=[1, 2, 3, 4]) == 12',
    25: 'assert candidate(digits=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == 328',
    26: 'assert candidate(digits=[1, 0, 0, 2]) == 5',
    27: 'assert candidate(digits=[0, 0, 2, 2, 4, 4, 6, 6, 8, 8]) == 96',
    28: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 0, 3]) == 1',
    29: 'assert candidate(digits=[0, 0, 0, 1, 1, 1, 2, 2, 2]) == 12',
    32: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 2, 2, 2, 2]) == 4',
    34: 'assert candidate(digits=[0, 1, 2, 3, 4, 5, 6, 7, 8, 0]) == 260',
    35: 'assert candidate(digits=[9, 9, 9, 9, 9, 9, 9, 9, 9, 0]) == 1',
    37: 'assert candidate(digits=[0, 1, 2, 2, 3, 4, 5]) == 63',
    38: 'assert candidate(digits=[9, 9, 9, 9, 9, 9, 8, 8, 8, 8]) == 4',
    39: 'assert candidate(digits=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4]) == 24',
    41: 'assert candidate(digits=[1, 2, 2, 3, 4, 4, 5, 6, 7, 8]) == 202',
    43: 'assert candidate(digits=[5, 5, 5, 5, 5, 5, 5, 5, 5, 0]) == 1',
    44: 'assert candidate(digits=[0, 0, 0, 0, 1, 1, 1, 1, 2, 2]) == 11',
    46: 'assert candidate(digits=[5, 5, 5, 5, 7, 7, 7, 7, 9, 9]) == 0',
    47: 'assert candidate(digits=[0, 2, 4, 6, 8, 0, 2, 4, 6, 8]) == 96',
    48: 'assert candidate(digits=[0, 1, 1, 2, 2, 3, 3, 4, 4, 5]) == 80',
    49: 'assert candidate(digits=[1, 3, 5, 7, 9, 1, 3, 5, 7, 9]) == 0',
    50: 'assert candidate(digits=[0, 0, 1, 1, 2, 2, 3, 3, 4, 4]) == 58',
    51: 'assert candidate(digits=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3]) == 9',
    53: 'assert candidate(digits=[2, 4, 6, 8, 1, 3, 5, 7, 9, 0]) == 328',
    56: 'assert candidate(digits=[1, 2, 3, 4, 5, 6]) == 60',
    57: 'assert candidate(digits=[0, 0, 1, 1, 2, 2, 3, 3, 4, 4]) == 58',
    59: 'assert candidate(digits=[8, 8, 8, 8, 8, 8, 8, 8, 8, 8]) == 1',
    61: 'assert candidate(digits=[5, 5, 5, 5, 5, 5, 5, 5, 5, 9]) == 0',
    64: 'assert candidate(digits=[2, 4, 6, 8, 0, 2, 4, 6, 8, 0]) == 96',
    67: 'assert candidate(digits=[0, 2, 4, 6, 8, 2, 4, 6, 8, 0]) == 96',
    68: 'assert candidate(digits=[7, 7, 7, 7, 7, 7, 7, 7, 7, 0]) == 1',
    69: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 0, 2]) == 1',
    70: 'assert candidate(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == 224',
    71: 'assert candidate(digits=[2, 4, 6, 8, 0, 0, 0, 0, 0, 0]) == 52',
    72: 'assert candidate(digits=[2, 4, 6, 8, 0, 1, 3, 5, 7, 9]) == 328',
    73: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0',
    74: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 3]) == 0',
    76: 'assert candidate(digits=[7, 7, 7, 7, 7, 7, 7, 7, 7, 2]) == 1',
    77: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 2]) == 1',
    78: 'assert candidate(digits=[2, 2, 2, 2, 2, 2, 2, 2, 2, 0]) == 3',
    79: 'assert candidate(digits=[0, 0, 0, 0, 0, 1, 1, 1, 2, 2]) == 11',
    80: 'assert candidate(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 0]) == 328',
    81: 'assert candidate(digits=[1, 3, 5, 7, 9, 1, 3, 5, 7, 9]) == 0',
    82: 'assert candidate(digits=[0, 2, 4, 6, 8, 1, 3, 5, 7, 9]) == 328',
    83: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 2]) == 1',
    85: 'assert candidate(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 9]) == 228',
    86: 'assert candidate(digits=[2, 2, 4, 4, 6, 6, 8, 8, 0, 0]) == 96',
    87: 'assert candidate(digits=[0, 0, 0, 1, 1, 1, 2, 2, 2]) == 12',
    88: 'assert candidate(digits=[7, 7, 7, 8, 8, 8, 9, 9, 9, 0]) == 21',
    89: 'assert candidate(digits=[1, 3, 5, 7, 9, 0, 2, 4, 6, 8]) == 328',
    91: 'assert candidate(digits=[0, 2, 4, 6, 8, 0, 2, 4, 6, 8]) == 96',
    92: 'assert candidate(digits=[2, 4, 6, 8, 0, 2, 4, 6, 8, 0]) == 96',
    93: 'assert candidate(digits=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5]) == 48',
    94: 'assert candidate(digits=[9, 0, 1, 2, 3, 4, 5, 6, 7, 8]) == 328',
    95: 'assert candidate(digits=[2, 4, 6, 8, 0, 0, 0, 1, 3, 5]) == 193',
    97: 'assert candidate(digits=[1, 0, 1, 0, 1, 0, 1, 0, 1, 0]) == 2',
    98: 'assert candidate(digits=[1, 2, 2, 3, 3, 3, 4, 5, 6, 6]) == 87',
    99: 'assert candidate(digits=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4]) == 24',
    100: 'assert candidate(digits=[2, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 1',
    102: 'assert candidate(digits=[1, 3, 5, 7, 9, 2, 4, 6, 8, 0]) == 328',
    103: 'assert candidate(digits=[2, 2, 4, 4, 6, 6, 8, 8, 0, 0]) == 96',
    104: 'assert candidate(digits=[1, 2, 2, 3, 3, 4, 4, 5, 5, 6]) == 90',
    105: 'assert candidate(digits=[9, 9, 8, 8, 7, 7, 6, 6, 5, 5]) == 48',
    106: 'assert candidate(digits=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3]) == 9',
    109: 'assert candidate(digits=[7, 7, 8, 8, 9, 9, 0, 0]) == 23',
    110: 'assert candidate(digits=[0, 1, 2, 3, 4, 4, 5, 6, 7, 8]) == 271',
    111: 'assert candidate(digits=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 0',
    112: 'assert candidate(digits=[1, 1, 1, 1, 1, 1, 1, 1, 2, 2]) == 3',
    114: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 1, 3]) == 4',
    115: 'assert candidate(digits=[1, 1, 1, 1, 1, 2, 2, 2, 2, 2]) == 4',
    116: 'assert candidate(digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1]) == 228',
    117: 'assert candidate(digits=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 1',
    118: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 0, 1]) == 1',
    119: 'assert candidate(digits=[0, 0, 0, 0, 0, 0, 0, 0, 0, 1]) == 1',
    122: 'assert candidate(digits=[2, 4, 6, 8, 2, 4, 6, 8, 0, 0]) == 96',
    124: 'assert candidate(digits=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == 328',
    125: 'assert candidate(digits=[0, 1, 1, 1, 2, 2, 2, 3, 3, 3]) == 21',
    126: 'assert candidate(digits=[7, 8, 9, 0, 2, 4, 6, 8, 0, 2]) == 166',
    127: 'assert candidate(digits=[0, 0, 2, 2, 4, 4, 6, 6, 8, 8]) == 96',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
