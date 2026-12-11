"""
Validation for LeetCode problem: maximize-the-minimum-game-score (question 3449, Hard)

Usage:
    python3 maximize-the-minimum-game-score.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxScore'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 94 of the CSV's 95 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [80]
TESTS = {
    0: 'assert candidate(points=[5, 3, 8, 2, 6], m=10) == 6',
    1: 'assert candidate(points=[5, 9, 3, 7], m=7) == 6',
    2: 'assert candidate(points=[1, 1, 1, 1, 1], m=5) == 1',
    3: 'assert candidate(points=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], m=20) == 2',
    4: 'assert candidate(points=[2, 4], m=3) == 4',
    5: 'assert candidate(points=[1, 1, 1, 1, 1], m=10) == 1',
    6: 'assert candidate(points=[100000, 100000, 100000, 100000, 100000], m=1000000) == 16666600000',
    7: 'assert candidate(points=[5, 9, 3, 7], m=6) == 5',
    8: 'assert candidate(points=[5, 9, 3, 7], m=10) == 9',
    9: 'assert candidate(points=[10, 10, 10, 10, 10], m=10) == 10',
    10: 'assert candidate(points=[1000000, 1000000, 1000000], m=1000000) == 250000000000',
    11: 'assert candidate(points=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], m=10) == 1',
    12: 'assert candidate(points=[5, 9, 3, 8], m=6) == 5',
    13: 'assert candidate(points=[2, 4], m=3) == 4',
    14: 'assert candidate(points=[1, 2, 3], m=5) == 2',
    15: 'assert candidate(points=[10, 10, 10, 10, 10], m=15) == 20',
    16: 'assert candidate(points=[1000000, 500000, 250000], m=1000000) == 100000000000',
    17: 'assert candidate(points=[1, 2, 3], m=5) == 2',
    18: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29], m=25) == 5',
    19: 'assert candidate(points=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], m=10) == 1',
    20: 'assert candidate(points=[1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000], m=50) == 5000',
    21: 'assert candidate(points=[100, 100, 100, 100, 100, 100], m=20) == 300',
    22: 'assert candidate(points=[1000000, 900000, 800000, 700000, 600000, 500000, 400000, 300000, 200000, 100000], m=50) == 1300000',
    23: 'assert candidate(points=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20], m=100) == 12',
    24: 'assert candidate(points=[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26], m=50) == 27',
    25: 'assert candidate(points=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], m=20) == 1',
    26: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], m=50) == 10',
    27: 'assert candidate(points=[3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45, 48, 51, 54, 57, 60], m=60) == 36',
    28: 'assert candidate(points=[1, 3, 2, 4, 3, 5, 4, 6, 5, 7, 6, 8, 7, 9, 8], m=25) == 4',
    29: 'assert candidate(points=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97], m=500) == 235',
    30: 'assert candidate(points=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], m=1000) == 85',
    31: 'assert candidate(points=[500000, 500000, 500000, 500000, 500000, 500000, 500000, 500000, 500000, 500000], m=10000000) == 500000000000',
    32: 'assert candidate(points=[10, 20, 30, 40, 50, 60], m=15) == 40',
    33: 'assert candidate(points=[1000, 900, 800, 700, 600, 500, 400, 300, 200, 100], m=30) == 700',
    34: 'assert candidate(points=[2, 3, 1, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], m=100) == 11',
    35: 'assert candidate(points=[100, 200, 300, 400, 500, 600, 700], m=20) == 500',
    36: 'assert candidate(points=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], m=18) == 3',
    37: 'assert candidate(points=[1000000, 500000, 250000, 125000, 62500], m=1000000) == 23809500000',
    38: 'assert candidate(points=[50, 40, 30, 20, 10], m=15) == 50',
    39: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], m=200) == 45',
    40: 'assert candidate(points=[1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11], m=40) == 6',
    41: 'assert candidate(points=[1, 10, 1, 10, 1, 10, 1, 10, 1, 10], m=15) == 1',
    42: 'assert candidate(points=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3], m=15) == 3',
    43: 'assert candidate(points=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10], m=30) == 70',
    44: 'assert candidate(points=[5, 8, 6, 7, 3, 4, 9, 10], m=25) == 12',
    45: 'assert candidate(points=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], m=100) == 30',
    46: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59], m=200) == 53',
    47: 'assert candidate(points=[10, 20, 30, 40, 50], m=12) == 30',
    48: 'assert candidate(points=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], m=20) == 10',
    49: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], m=18) == 4',
    50: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], m=60) == 12',
    51: 'assert candidate(points=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], m=100) == 15',
    52: 'assert candidate(points=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95], m=25) == 35',
    53: 'assert candidate(points=[1000000, 900000, 800000, 700000, 600000, 500000, 400000, 300000, 200000, 100000], m=30) == 700000',
    54: 'assert candidate(points=[1, 10, 1, 10, 1, 10, 1, 10, 1, 10], m=20) == 2',
    55: 'assert candidate(points=[10, 20, 30, 40, 50], m=15) == 50',
    56: 'assert candidate(points=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], m=50) == 130',
    57: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39], m=50) == 13',
    58: 'assert candidate(points=[10, 5, 20, 15, 30, 25, 40, 35, 50, 45], m=30) == 35',
    59: 'assert candidate(points=[1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000], m=10000) == 1000',
    60: 'assert candidate(points=[1000000, 900000, 800000, 700000, 600000, 500000, 400000, 300000, 200000, 100000], m=1000000) == 27975000000',
    61: 'assert candidate(points=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], m=20) == 2',
    62: 'assert candidate(points=[2, 5, 3, 8, 6, 4, 7, 1, 9], m=25) == 5',
    63: 'assert candidate(points=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], m=20) == 50',
    64: 'assert candidate(points=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], m=30) == 5',
    65: 'assert candidate(points=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200], m=150) == 330',
    66: 'assert candidate(points=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], m=50) == 5',
    67: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21], m=30) == 9',
    68: 'assert candidate(points=[9, 8, 7, 6, 5, 4, 3, 2, 1], m=18) == 4',
    69: 'assert candidate(points=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300], m=150) == 290',
    70: 'assert candidate(points=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], m=30) == 14',
    71: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], m=20) == 5',
    72: 'assert candidate(points=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], m=30) == 700',
    73: 'assert candidate(points=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100], m=100) == 500',
    74: 'assert candidate(points=[1, 2, 1, 3, 1, 4, 1, 5, 1, 6, 1, 7, 1, 8, 1], m=30) == 1',
    75: 'assert candidate(points=[1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14], m=40) == 8',
    76: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], m=30) == 6',
    77: 'assert candidate(points=[100, 50, 200, 150, 300], m=25) == 450',
    78: 'assert candidate(points=[10000, 20000, 30000, 40000, 50000, 60000, 70000, 80000, 90000, 100000, 110000, 120000, 130000, 140000, 150000], m=1500000) == 3709550000',
    79: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50], m=300) == 53',
    81: 'assert candidate(points=[100000, 200000, 300000, 400000, 500000, 600000, 700000, 800000, 900000, 1000000], m=100) == 2700000',
    82: 'assert candidate(points=[1, 10, 100, 1000, 10000, 100000, 1000000, 500000, 250000, 125000], m=50) == 21',
    83: 'assert candidate(points=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], m=20) == 3',
    84: 'assert candidate(points=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47], m=30) == 11',
    85: 'assert candidate(points=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3, 5, 9], m=100) == 4',
    86: 'assert candidate(points=[1000000, 1000000, 1000000, 1000000, 1000000], m=1000000) == 166666000000',
    87: 'assert candidate(points=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], m=20) == 5',
    88: 'assert candidate(points=[5, 4, 3, 2, 1], m=10) == 3',
    89: 'assert candidate(points=[5, 3, 8, 6, 2, 7, 4, 9, 1], m=18) == 3',
    90: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49], m=50) == 10',
    91: 'assert candidate(points=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60], m=100) == 38',
    92: 'assert candidate(points=[100000, 90000, 80000, 70000, 60000], m=30) == 360000',
    93: 'assert candidate(points=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], m=1000) == 12',
    94: 'assert candidate(points=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99], m=1000) == 262',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
