"""
Validation for LeetCode problem: properties-graph (question 3493, Medium)

Usage:
    python3 properties-graph.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().numberOfComponents'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 92 of the CSV's 95 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [13, 37, 66]
TESTS = {
    0: 'assert candidate(properties=[[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7]], k=3) == 1',
    1: 'assert candidate(properties=[[10, 20, 30], [30, 40, 50], [40, 50, 60], [50, 60, 70]], k=1) == 1',
    2: 'assert candidate(properties=[[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], k=4) == 4',
    3: 'assert candidate(properties=[[1, 1, 1], [1, 1, 1], [1, 1, 1]], k=1) == 1',
    4: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], k=1) == 1',
    5: 'assert candidate(properties=[[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]], k=4) == 3',
    6: 'assert candidate(properties=[[1, 1], [1, 1]], k=2) == 2',
    7: 'assert candidate(properties=[[1, 2, 3], [2, 3, 4], [3, 4, 5], [4, 5, 6]], k=2) == 1',
    8: 'assert candidate(properties=[[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9]], k=1) == 1',
    9: 'assert candidate(properties=[[10, 20, 30], [20, 30, 40], [30, 40, 50], [40, 50, 60]], k=2) == 1',
    10: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5]], k=1) == 1',
    11: 'assert candidate(properties=[[1, 2], [1, 1], [3, 4], [4, 5], [5, 6], [7, 7]], k=1) == 3',
    12: 'assert candidate(properties=[[1], [2], [3], [4], [5]], k=1) == 5',
    14: 'assert candidate(properties=[[1, 2, 3], [2, 3, 4], [4, 3, 5]], k=2) == 1',
    15: 'assert candidate(properties=[[10, 20, 30], [10, 20, 30], [10, 20, 30], [10, 20, 30]], k=2) == 1',
    16: 'assert candidate(properties=[[1, 2, 3], [4, 5, 6], [7, 8, 9]], k=2) == 3',
    17: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [1, 11, 21, 31, 41, 51, 61, 71, 81, 91]], k=2) == 3',
    18: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9], [2, 3, 4, 5, 6, 7, 8, 9, 10], [3, 4, 5, 6, 7, 8, 9, 10, 11]], k=4) == 1',
    19: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [10, 11, 12, 13, 14, 15, 16, 17, 18, 19]], k=4) == 2',
    20: 'assert candidate(properties=[[5, 5, 5], [5, 5, 5], [5, 5, 5], [5, 5, 5], [5, 5, 5], [5, 5, 5]], k=3) == 6',
    21: 'assert candidate(properties=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 3, 4, 5, 6], [6, 5, 4, 3, 2], [3, 4, 5, 6, 7]], k=4) == 1',
    22: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], [1, 2, 3, 4, 5, 6, 7, 8, 9, 12]], k=5) == 1',
    23: 'assert candidate(properties=[[1, 1, 1, 1], [1, 1, 1, 2], [1, 1, 2, 2], [1, 2, 2, 2]], k=3) == 4',
    24: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21]], k=10) == 1',
    25: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [1, 4, 7, 10, 13, 16, 19, 22, 25, 28]], k=3) == 1',
    26: 'assert candidate(properties=[[1, 2, 3], [2, 3, 4], [4, 3, 5], [5, 6, 7], [7, 8, 9]], k=2) == 3',
    27: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6], [6, 7, 8, 9, 10, 11], [11, 12, 13, 14, 15, 16], [16, 17, 18, 19, 20, 21]], k=3) == 4',
    28: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 11], [1, 2, 3, 4, 5, 6, 7, 8, 9, 12], [1, 2, 3, 4, 5, 6, 7, 8, 9, 13]], k=5) == 1',
    29: 'assert candidate(properties=[[10, 20, 30, 40, 50], [50, 40, 30, 20, 10], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [10, 15, 20, 25, 30]], k=2) == 2',
    30: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], k=5) == 1',
    31: 'assert candidate(properties=[[5, 10, 15, 20], [10, 15, 20, 25], [15, 20, 25, 30], [20, 25, 30, 35], [25, 30, 35, 40]], k=3) == 1',
    32: 'assert candidate(properties=[[1, 1, 1, 1], [2, 2, 2, 2], [1, 1, 2, 2], [2, 2, 1, 1], [1, 2, 1, 2], [2, 1, 2, 1]], k=2) == 3',
    33: 'assert candidate(properties=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3], [1, 2, 3, 4, 5], [2, 3, 4, 5, 6]], k=3) == 4',
    34: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]], k=1) == 1',
    35: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 1], [1, 3], [2, 4], [1, 4], [2, 3]], k=1) == 1',
    36: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 1]], k=1) == 1',
    38: 'assert candidate(properties=[[1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, 6, 7], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]], k=3) == 1',
    39: 'assert candidate(properties=[[1, 2, 3], [2, 3, 4], [4, 5, 6], [6, 7, 8], [8, 9, 10], [10, 11, 12]], k=2) == 5',
    40: 'assert candidate(properties=[[10, 20, 30], [20, 30, 40], [30, 40, 50], [40, 50, 60], [50, 60, 70]], k=2) == 1',
    41: 'assert candidate(properties=[[1, 1, 1], [1, 1, 2], [1, 2, 2], [2, 2, 2], [2, 2, 3], [2, 3, 3], [3, 3, 3]], k=2) == 5',
    42: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [21, 22, 23, 24, 25, 26, 27, 28, 29, 30]], k=1) == 3',
    43: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], k=5) == 1',
    44: 'assert candidate(properties=[[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], [1, 2, 2, 3, 3, 4, 4, 5, 5, 6], [1, 1, 2, 3, 3, 4, 4, 5, 6, 6], [1, 2, 2, 3, 3, 4, 4, 5, 6, 7], [1, 2, 2, 3, 3, 4, 4, 5, 6, 8]], k=4) == 1',
    45: 'assert candidate(properties=[[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9]], k=1) == 1',
    46: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10]], k=1) == 1',
    47: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]], k=15) == 1',
    48: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [21, 22, 23, 24, 25, 26, 27, 28, 29, 30]], k=5) == 3',
    49: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]], k=10) == 1',
    50: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]], k=5) == 1',
    51: 'assert candidate(properties=[[10, 20, 30, 40, 50], [10, 20, 30, 60, 70], [10, 20, 50, 60, 70], [10, 50, 60, 70, 80]], k=2) == 1',
    52: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 2, 3, 4, 5, 6, 7, 8, 9, 10], [3, 3, 3, 4, 5, 6, 7, 8, 9, 10]], k=3) == 1',
    53: 'assert candidate(properties=[[1, 2, 3], [2, 3, 4], [3, 4, 5], [4, 5, 6], [5, 6, 7], [6, 7, 8], [7, 8, 9], [8, 9, 10]], k=2) == 1',
    54: 'assert candidate(properties=[[1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [1, 2, 3, 4], [4, 5, 6, 7]], k=2) == 5',
    55: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39]], k=6) == 1',
    56: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], k=5) == 1',
    57: 'assert candidate(properties=[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16], [1, 5, 9, 13], [2, 6, 10, 14], [3, 7, 11, 15], [4, 8, 12, 16]], k=1) == 1',
    58: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]], k=6) == 1',
    59: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [21, 22, 23, 24, 25, 26, 27, 28, 29, 30], [31, 32, 33, 34, 35, 36, 37, 38, 39, 40]], k=1) == 4',
    60: 'assert candidate(properties=[[1, 1, 2, 2], [2, 2, 3, 3], [3, 3, 4, 4], [4, 4, 1, 1]], k=2) == 4',
    61: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 1], [1, 3], [3, 5]], k=1) == 1',
    62: 'assert candidate(properties=[[1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, 6, 7], [4, 5, 6, 7, 8]], k=3) == 1',
    63: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 1], [3, 4, 5, 6, 7, 8, 9, 10, 1, 2], [4, 5, 6, 7, 8, 9, 10, 1, 2, 3]], k=3) == 1',
    64: 'assert candidate(properties=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], k=5) == 4',
    65: 'assert candidate(properties=[[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]], k=3) == 1',
    67: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [3, 6, 9, 12, 15, 18, 21, 24, 27, 30], [4, 8, 12, 16, 20, 24, 28, 32, 36, 40]], k=4) == 2',
    68: 'assert candidate(properties=[[1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [1, 2, 3, 4]], k=2) == 4',
    69: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 1], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 2]], k=5) == 1',
    70: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29]], k=5) == 1',
    71: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]], k=5) == 1',
    72: 'assert candidate(properties=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], [4, 4, 4, 4, 4, 4, 4, 4, 4, 4]], k=5) == 4',
    73: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]], k=5) == 1',
    74: 'assert candidate(properties=[[1, 1, 2, 2], [2, 2, 3, 3], [3, 3, 4, 4], [4, 4, 5, 5], [5, 5, 6, 6]], k=2) == 5',
    75: 'assert candidate(properties=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3], [4, 4, 4, 4, 4], [5, 5, 5, 5, 5]], k=1) == 5',
    76: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], k=8) == 1',
    77: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6], [2, 3, 4, 5, 6, 7], [3, 4, 5, 6, 7, 8], [4, 5, 6, 7, 8, 9]], k=4) == 1',
    78: 'assert candidate(properties=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 1], [1, 3], [2, 4], [3, 5], [4, 1], [5, 2]], k=1) == 1',
    79: 'assert candidate(properties=[[10, 20, 30], [10, 20, 40], [10, 30, 50], [20, 30, 60], [30, 40, 50]], k=2) == 1',
    80: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]], k=2) == 1',
    81: 'assert candidate(properties=[[1, 2, 2, 3, 4, 4, 5], [2, 3, 3, 4, 4, 5, 5], [3, 4, 4, 5, 5, 6, 6], [4, 5, 5, 6, 6, 7, 7], [5, 6, 6, 7, 7, 8, 8]], k=3) == 1',
    82: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6], [2, 3, 4, 5, 6, 7], [3, 4, 5, 6, 7, 8], [4, 5, 6, 7, 8, 9], [5, 6, 7, 8, 9, 10]], k=4) == 1',
    83: 'assert candidate(properties=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [1, 6, 2, 7, 3], [8, 4, 9, 5, 10], [11, 12, 13, 14, 15]], k=2) == 2',
    84: 'assert candidate(properties=[[1, 1, 1, 1], [1, 1, 1, 2], [1, 1, 2, 2], [1, 2, 2, 2], [2, 2, 2, 2]], k=3) == 5',
    85: 'assert candidate(properties=[[1, 1, 1, 1], [1, 1, 1, 2], [1, 1, 2, 2], [1, 2, 2, 2], [2, 2, 2, 2]], k=3) == 5',
    86: 'assert candidate(properties=[[1, 2, 3, 4, 5], [2, 3, 4, 5, 6], [3, 4, 5, 6, 7], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]], k=3) == 1',
    87: 'assert candidate(properties=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5]], k=3) == 1',
    88: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], k=4) == 1',
    89: 'assert candidate(properties=[[1, 2, 3, 4, 5], [5, 6, 7, 8, 9], [9, 10, 11, 12, 13], [13, 14, 15, 16, 17], [17, 18, 19, 20, 21], [21, 22, 23, 24, 25]], k=2) == 6',
    90: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]], k=5) == 1',
    91: 'assert candidate(properties=[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [1, 4, 7], [2, 5, 8], [3, 6, 9]], k=1) == 3',
    92: 'assert candidate(properties=[[1, 1, 1], [1, 1, 2], [1, 2, 2], [2, 2, 2], [2, 2, 1]], k=2) == 3',
    93: 'assert candidate(properties=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10]], k=1) == 10',
    94: 'assert candidate(properties=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 1], [3, 4, 5, 6, 7, 8, 9, 10, 1, 2]], k=4) == 1',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
