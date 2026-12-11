"""
Validation for LeetCode problem: fruits-into-baskets-iii (question 3479, Medium)

Usage:
    python3 fruits-into-baskets-iii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().numOfUnplacedFruits'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 100 of the CSV's 101 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [71]
TESTS = {
    0: 'assert candidate(fruits=[5, 5, 5, 5, 5], baskets=[1, 2, 3, 4, 5]) == 4',
    1: 'assert candidate(fruits=[4, 2, 5], baskets=[3, 5, 4]) == 1',
    2: 'assert candidate(fruits=[1, 1, 1, 1], baskets=[1, 1, 1, 1]) == 0',
    3: 'assert candidate(fruits=[1000000000, 1000000000], baskets=[999999999, 1000000000]) == 1',
    4: 'assert candidate(fruits=[1000000000], baskets=[1000000000]) == 0',
    5: 'assert candidate(fruits=[1, 2, 3, 4], baskets=[4, 3, 2, 1]) == 2',
    6: 'assert candidate(fruits=[1, 1, 1, 1, 1], baskets=[1, 1, 1, 1, 1]) == 0',
    7: 'assert candidate(fruits=[1, 2, 3, 4], baskets=[10, 10, 10, 10]) == 0',
    8: 'assert candidate(fruits=[10, 9, 8, 7, 6], baskets=[6, 7, 8, 9, 10]) == 0',
    9: 'assert candidate(fruits=[5, 5, 5, 5], baskets=[5, 5, 5, 5]) == 0',
    10: 'assert candidate(fruits=[1, 10, 100, 1000], baskets=[1000, 100, 10, 1]) == 2',
    11: 'assert candidate(fruits=[7, 8, 9], baskets=[6, 7, 8]) == 1',
    12: 'assert candidate(fruits=[10, 10, 10], baskets=[5, 5, 5]) == 3',
    13: 'assert candidate(fruits=[1, 2, 3, 4, 5], baskets=[5, 4, 3, 2, 1]) == 2',
    14: 'assert candidate(fruits=[10, 20, 30], baskets=[5, 15, 25]) == 1',
    15: 'assert candidate(fruits=[3, 6, 1], baskets=[6, 4, 7]) == 0',
    16: 'assert candidate(fruits=[9, 7, 5, 3, 1], baskets=[1, 3, 5, 7, 9]) == 0',
    17: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == 1',
    18: 'assert candidate(fruits=[5, 15, 25, 35, 45], baskets=[10, 20, 30, 40, 50]) == 0',
    19: 'assert candidate(fruits=[5, 5, 5, 5, 5], baskets=[5, 5, 5, 5, 5]) == 0',
    20: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], baskets=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1]) == 5',
    21: 'assert candidate(fruits=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], baskets=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 0',
    22: 'assert candidate(fruits=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 4',
    23: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    24: 'assert candidate(fruits=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], baskets=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1]) == 5',
    25: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 0',
    26: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[50, 40, 30, 20, 10]) == 2',
    27: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[20, 30, 40, 50, 60]) == 0',
    28: 'assert candidate(fruits=[1000000000, 500000000, 250000000, 125000000, 62500000], baskets=[62500000, 125000000, 250000000, 500000000, 1000000000]) == 0',
    29: 'assert candidate(fruits=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 0',
    30: 'assert candidate(fruits=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], baskets=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5]) == 0',
    31: 'assert candidate(fruits=[9, 8, 7, 6, 5, 4, 3, 2, 1, 1], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 0',
    32: 'assert candidate(fruits=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], baskets=[1000, 900, 800, 700, 600, 500, 400, 300, 200, 100]) == 5',
    33: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[25, 35, 15, 45, 55]) == 1',
    34: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60], baskets=[15, 25, 35, 45, 55, 65]) == 0',
    35: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 5',
    36: 'assert candidate(fruits=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    37: 'assert candidate(fruits=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], baskets=[1, 1, 1, 1, 1, 1, 1, 1, 1, 10]) == 9',
    38: 'assert candidate(fruits=[1000000000, 999999999, 888888888, 777777777, 666666666], baskets=[999999999, 888888888, 777777777, 666666666, 555555555]) == 1',
    39: 'assert candidate(fruits=[1000000000], baskets=[999999999]) == 1',
    40: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], baskets=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 0',
    41: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 5',
    42: 'assert candidate(fruits=[1, 2, 4, 8, 16, 32, 64, 128, 256, 512], baskets=[1024, 512, 256, 128, 64, 32, 16, 8, 4, 2]) == 4',
    43: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 10',
    44: 'assert candidate(fruits=[7, 3, 8, 2, 9, 5], baskets=[10, 5, 8, 4, 9, 6]) == 0',
    45: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 0',
    46: 'assert candidate(fruits=[5, 5, 5, 5, 5], baskets=[1, 1, 1, 1, 10]) == 4',
    47: 'assert candidate(fruits=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60], baskets=[60, 55, 50, 45, 40, 35, 30, 25, 20, 15, 10, 5]) == 6',
    48: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11, 13], baskets=[13, 11, 9, 7, 5, 3, 1]) == 3',
    49: 'assert candidate(fruits=[10, 10, 10, 10, 10, 10], baskets=[5, 5, 5, 5, 5, 5]) == 6',
    50: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], baskets=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 0',
    51: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[5, 15, 25, 35, 45]) == 1',
    52: 'assert candidate(fruits=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], baskets=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == 1',
    53: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120], baskets=[120, 110, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 6',
    54: 'assert candidate(fruits=[9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == 0',
    55: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[500, 400, 300, 200, 100]) == 2',
    56: 'assert candidate(fruits=[1, 10, 100, 1000, 10000, 100000, 1000000, 10000000, 100000000, 1000000000], baskets=[10, 100, 1000, 10000, 100000, 1000000, 10000000, 100000000, 1000000000, 1]) == 1',
    57: 'assert candidate(fruits=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], baskets=[50, 45, 40, 35, 30, 25, 20, 15, 10, 5]) == 5',
    58: 'assert candidate(fruits=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91], baskets=[91, 92, 93, 94, 95, 96, 97, 98, 99, 100]) == 0',
    59: 'assert candidate(fruits=[50, 40, 30, 20, 10], baskets=[10, 20, 30, 40, 50]) == 0',
    60: 'assert candidate(fruits=[999999999, 999999998, 999999997, 999999996, 999999995], baskets=[1000000000, 1000000000, 1000000000, 1000000000, 1000000000]) == 0',
    61: 'assert candidate(fruits=[5, 7, 3, 8, 2, 6], baskets=[4, 5, 7, 6, 8, 3]) == 1',
    62: 'assert candidate(fruits=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7], baskets=[5, 5, 5, 5, 5, 10, 10, 10, 10, 10]) == 5',
    63: 'assert candidate(fruits=[1, 2, 2, 3, 3, 3, 4, 4, 4, 4], baskets=[2, 2, 3, 3, 3, 4, 4, 4, 4, 4]) == 0',
    64: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 0',
    65: 'assert candidate(fruits=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], baskets=[5, 4, 3, 2, 1, 5, 4, 3, 2, 1]) == 4',
    66: 'assert candidate(fruits=[5, 3, 8, 6, 2], baskets=[4, 7, 8, 5, 1]) == 1',
    67: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[5, 25, 15, 40, 30]) == 2',
    68: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], baskets=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 0',
    69: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 0',
    70: 'assert candidate(fruits=[1, 1, 1, 1, 10], baskets=[10, 10, 10, 10, 1]) == 1',
    72: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[1, 1, 1, 1, 1]) == 5',
    73: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[5, 15, 25, 35, 45]) == 1',
    74: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 9',
    75: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], baskets=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 7',
    76: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60], baskets=[60, 50, 40, 30, 20, 10]) == 3',
    77: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[100, 100, 100, 100, 1]) == 1',
    78: 'assert candidate(fruits=[5, 5, 5, 5, 5], baskets=[3, 3, 3, 3, 3]) == 5',
    79: 'assert candidate(fruits=[500, 400, 300, 200, 100], baskets=[100, 200, 300, 400, 500]) == 0',
    80: 'assert candidate(fruits=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], baskets=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 10',
    81: 'assert candidate(fruits=[1, 3, 5, 7, 9], baskets=[2, 4, 6, 8, 10]) == 0',
    82: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[150, 250, 350, 450, 550]) == 0',
    83: 'assert candidate(fruits=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], baskets=[20, 18, 16, 14, 12, 10, 8, 6, 4, 2]) == 5',
    84: 'assert candidate(fruits=[999999999, 999999998, 999999997, 999999996], baskets=[999999996, 999999997, 999999998, 999999999]) == 0',
    85: 'assert candidate(fruits=[2, 4, 6, 8, 10], baskets=[1, 3, 5, 7, 9]) == 1',
    86: 'assert candidate(fruits=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 9',
    87: 'assert candidate(fruits=[9, 11, 13, 15, 17], baskets=[18, 19, 20, 21, 22]) == 0',
    88: 'assert candidate(fruits=[10, 10, 10, 10, 10], baskets=[5, 5, 5, 5, 5]) == 5',
    89: 'assert candidate(fruits=[1000000000, 1000000000, 1000000000], baskets=[999999999, 999999999, 999999999]) == 3',
    90: 'assert candidate(fruits=[1, 2, 4, 8, 16, 32, 64, 128, 256, 512], baskets=[1, 2, 4, 8, 16, 32, 64, 128, 256, 1024]) == 0',
    91: 'assert candidate(fruits=[9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 10]) == 0',
    92: 'assert candidate(fruits=[9, 8, 7, 6, 5], baskets=[10, 9, 8, 7, 6]) == 0',
    93: 'assert candidate(fruits=[1000000000, 1000000000, 1000000000], baskets=[999999999, 999999999, 1000000000]) == 2',
    94: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], baskets=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 10',
    95: 'assert candidate(fruits=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 9',
    96: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 0',
    97: 'assert candidate(fruits=[2, 3, 1, 5, 4], baskets=[5, 3, 4, 2, 1]) == 2',
    98: 'assert candidate(fruits=[50, 50, 50, 50, 50], baskets=[40, 40, 60, 60, 60]) == 2',
    99: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11], baskets=[2, 4, 6, 8, 10, 12]) == 0',
    100: 'assert candidate(fruits=[1000000000, 999999999, 888888888, 777777777, 666666666], baskets=[666666666, 777777777, 888888888, 999999999, 1000000000]) == 0',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
