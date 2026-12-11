"""
Validation for LeetCode problem: zero-array-transformation-iv (question 3489, Medium)

Usage:
    python3 zero-array-transformation-iv.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minZeroArray'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 84 of the CSV's 100 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [10, 17, 18, 23, 25, 37, 43, 45, 48, 56, 60, 67, 68, 80, 81, 96]
TESTS = {
    0: 'assert candidate(nums=[1, 2, 3, 2, 6], queries=[[0, 1, 1], [0, 2, 1], [1, 4, 2], [4, 4, 4], [3, 4, 1], [4, 4, 5]]) == 4',
    1: 'assert candidate(nums=[2, 0, 2], queries=[[0, 2, 1], [0, 2, 1], [1, 1, 3]]) == 2',
    2: 'assert candidate(nums=[1, 2, 3, 2, 1], queries=[[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 4, 1]]) == 4',
    3: 'assert candidate(nums=[4, 3, 2, 1], queries=[[1, 3, 2], [0, 2, 1]]) == -1',
    4: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [0, 9, 2], [0, 9, 3], [0, 9, 4], [0, 9, 5], [0, 9, 6], [0, 9, 7], [0, 9, 8], [0, 9, 9], [0, 9, 10]]) == 4',
    5: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 10',
    6: 'assert candidate(nums=[2, 4, 6, 8, 10, 8, 6, 4, 2, 0], queries=[[0, 4, 2], [1, 5, 3], [2, 6, 4], [3, 7, 5], [4, 8, 6]]) == -1',
    7: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 4, 1], [2, 6, 2], [1, 7, 3], [0, 9, 4], [3, 5, 5]]) == -1',
    8: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 1',
    9: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], queries=[[0, 4, 10], [5, 9, 10], [0, 9, 5]]) == -1',
    11: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], queries=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1]]) == -1',
    12: 'assert candidate(nums=[5, 6, 7, 8, 9, 10, 11, 12, 13, 14], queries=[[0, 9, 1], [1, 8, 2], [2, 7, 3], [3, 6, 4], [4, 5, 5]]) == -1',
    13: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], queries=[[0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5]]) == 2',
    14: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], queries=[[0, 2, 3], [3, 5, 3], [6, 8, 3], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 6',
    15: 'assert candidate(nums=[8, 7, 6, 5, 4, 3, 2, 1, 0, 1], queries=[[0, 9, 1], [0, 4, 2], [5, 9, 2], [0, 9, 3], [0, 9, 4]]) == 5',
    16: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1]]) == 10',
    19: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0], queries=[[0, 9, 1], [0, 4, 2], [5, 9, 3], [0, 2, 1], [7, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 10',
    20: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 0, 10], [1, 1, 10], [2, 2, 10], [3, 3, 10], [4, 4, 10], [5, 5, 10], [6, 6, 10], [7, 7, 10], [8, 8, 10], [9, 9, 10]]) == -1',
    21: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0], queries=[[0, 9, 1], [0, 8, 2], [0, 7, 3], [0, 6, 4], [0, 5, 5]]) == 4',
    22: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 1',
    24: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [0, 9, 2], [0, 9, 3], [0, 9, 4], [0, 9, 5], [0, 9, 6], [0, 9, 7], [0, 9, 8], [0, 9, 9], [0, 9, 10]]) == 4',
    26: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], queries=[[0, 4, 5], [5, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5], [0, 9, 5]]) == -1',
    27: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0], queries=[[0, 9, 1], [1, 8, 1], [2, 7, 1], [3, 6, 1], [4, 5, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == -1',
    28: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2], queries=[[0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 3',
    29: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 1',
    30: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 10',
    31: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1]]) == 10',
    32: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], queries=[[0, 1, 1], [2, 3, 2], [4, 5, 3], [6, 7, 4], [8, 9, 5], [0, 9, 1], [2, 7, 2], [1, 8, 3], [3, 6, 4], [4, 5, 5]]) == 5',
    33: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [0, 4, 2], [5, 9, 3], [0, 2, 1], [7, 9, 1], [0, 9, 1]]) == -1',
    34: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], queries=[[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2], [5, 6, 2], [6, 7, 2], [7, 8, 2], [8, 9, 2], [9, 9, 2]]) == -1',
    35: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], queries=[[0, 4, 1], [1, 5, 1], [2, 6, 1], [3, 7, 1], [4, 8, 1], [5, 9, 1]]) == -1',
    36: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 6',
    38: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10]]) == -1',
    39: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 3',
    40: 'assert candidate(nums=[3, 6, 9, 12, 15, 18, 21, 24, 27, 30], queries=[[0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3], [0, 9, 3]]) == 10',
    41: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 10',
    42: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [0, 8, 1], [0, 7, 1], [0, 6, 1], [0, 5, 1], [0, 4, 1], [0, 3, 1], [0, 2, 1], [0, 1, 1]]) == -1',
    44: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], queries=[[0, 4, 2], [0, 4, 2], [0, 4, 2], [5, 9, 2], [5, 9, 2], [5, 9, 2]]) == -1',
    46: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 9, 1], [1, 8, 1], [2, 7, 1], [3, 6, 1], [4, 5, 1], [0, 9, 1], [1, 8, 1], [2, 7, 1], [3, 6, 1], [4, 5, 1]]) == -1',
    47: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 5',
    49: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2], [5, 6, 2], [6, 7, 2], [7, 8, 2], [8, 9, 2], [9, 9, 2]]) == -1',
    50: 'assert candidate(nums=[10, 20, 30, 40, 50], queries=[[0, 0, 10], [1, 1, 10], [2, 2, 10], [3, 3, 10], [4, 4, 10], [0, 4, 5]]) == -1',
    51: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 1], [0, 8, 1], [1, 8, 1], [1, 7, 1], [2, 7, 1], [2, 6, 1], [3, 6, 1], [3, 5, 1], [4, 5, 1]]) == 1',
    52: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], queries=[[0, 9, 2], [1, 8, 2], [2, 7, 2], [3, 6, 2], [4, 5, 2], [0, 9, 1], [0, 9, 1]]) == -1',
    53: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10]]) == -1',
    54: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 6',
    55: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], queries=[[0, 2, 1], [3, 5, 1], [6, 8, 1], [0, 9, 3]]) == 4',
    57: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], queries=[[0, 9, 1], [0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == -1',
    58: 'assert candidate(nums=[7, 6, 5, 4, 3, 2, 1], queries=[[0, 3, 2], [1, 2, 1], [2, 5, 3], [0, 6, 1], [1, 4, 4]]) == -1',
    59: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 10], [1, 8, 8], [2, 7, 6], [3, 6, 4], [4, 5, 2], [0, 9, 10], [1, 8, 8], [2, 7, 6], [3, 6, 4], [4, 5, 2]]) == -1',
    61: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7], queries=[[0, 6, 1], [1, 5, 2], [2, 4, 3], [3, 3, 4]]) == -1',
    62: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 4, 1], [1, 5, 2], [2, 6, 3], [3, 7, 4], [4, 8, 5], [5, 9, 6]]) == -1',
    63: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [1, 8, 1], [2, 7, 1], [3, 6, 1], [4, 5, 1]]) == -1',
    64: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [0, 4, 1], [5, 9, 1], [2, 7, 1], [3, 6, 1]]) == -1',
    65: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 2, 3], [1, 3, 3], [2, 4, 3], [3, 5, 3], [4, 6, 3], [5, 7, 3], [6, 8, 3], [7, 9, 3], [8, 9, 3], [9, 9, 3]]) == -1',
    66: 'assert candidate(nums=[5, 5, 5, 5, 5], queries=[[0, 4, 2], [0, 4, 2], [0, 4, 2], [0, 4, 2], [0, 4, 2]]) == -1',
    69: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [0, 8, 1], [0, 7, 1], [0, 6, 1], [0, 5, 1], [0, 4, 1], [0, 3, 1], [0, 2, 1], [0, 1, 1], [0, 0, 1]]) == 10',
    70: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 2',
    71: 'assert candidate(nums=[100, 100, 100, 100, 100], queries=[[0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10], [0, 4, 10]]) == 10',
    72: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1], [9, 9, 1]]) == -1',
    73: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], queries=[[0, 9, 3], [0, 9, 2], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == -1',
    74: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 1], [1, 8, 2], [2, 7, 3], [3, 6, 4], [4, 5, 5], [0, 4, 6], [5, 9, 7]]) == -1',
    75: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[[0, 9, 1], [1, 8, 1], [2, 7, 1], [3, 6, 1], [4, 5, 1]]) == -1',
    76: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, 1, 2, 3, 4], queries=[[0, 9, 1], [0, 4, 2], [5, 9, 3], [2, 7, 1], [3, 6, 2]]) == -1',
    77: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7], queries=[[0, 6, 1], [1, 5, 2], [2, 4, 3], [3, 6, 4], [0, 3, 5]]) == -1',
    78: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10]]) == -1',
    79: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 1], [0, 8, 1], [0, 7, 1], [0, 6, 1], [0, 5, 1], [0, 4, 1], [0, 3, 1], [0, 2, 1], [0, 1, 1], [0, 0, 1]]) == 1',
    82: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0], queries=[[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2], [4, 5, 2], [5, 6, 2], [6, 7, 2], [7, 8, 2], [8, 9, 2]]) == -1',
    83: 'assert candidate(nums=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 0',
    84: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, 1, 2, 3, 4], queries=[[0, 2, 1], [1, 3, 2], [2, 4, 3], [3, 5, 4], [4, 6, 5], [5, 7, 6], [6, 8, 7], [7, 9, 8]]) == -1',
    85: 'assert candidate(nums=[5, 5, 5, 5, 5], queries=[[0, 4, 1], [1, 3, 2], [2, 2, 3], [0, 4, 1]]) == -1',
    86: 'assert candidate(nums=[6, 6, 6, 6, 6, 6, 6, 6, 6, 6], queries=[[0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 6',
    87: 'assert candidate(nums=[15, 10, 5, 10, 15], queries=[[0, 4, 5], [1, 3, 3], [2, 2, 2], [0, 4, 4]]) == -1',
    88: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[[0, 4, 2], [5, 9, 2], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 10',
    89: 'assert candidate(nums=[3, 3, 3, 3, 3, 3], queries=[[0, 5, 1], [1, 4, 1], [2, 3, 1], [0, 2, 2], [3, 5, 2]]) == 5',
    90: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 4, 1], [5, 9, 1], [0, 9, 1], [0, 4, 1]]) == 8',
    91: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], queries=[[0, 9, 2], [1, 8, 2], [2, 7, 2], [3, 6, 2], [4, 5, 2]]) == -1',
    92: 'assert candidate(nums=[20, 18, 16, 14, 12, 10, 8, 6, 4, 2], queries=[[0, 2, 3], [1, 3, 3], [2, 4, 3], [3, 5, 3], [4, 6, 3], [5, 7, 3], [6, 8, 3], [7, 9, 3], [8, 9, 3]]) == -1',
    93: 'assert candidate(nums=[5, 4, 3, 2, 1], queries=[[0, 4, 1], [0, 3, 2], [1, 2, 3], [2, 4, 4], [3, 4, 5]]) == -1',
    94: 'assert candidate(nums=[5, 5, 5, 5, 5], queries=[[0, 0, 5], [1, 1, 5], [2, 2, 5], [3, 3, 5], [4, 4, 5], [0, 4, 5]]) == 5',
    95: 'assert candidate(nums=[1, 3, 5, 7, 9, 7, 5, 3, 1], queries=[[0, 8, 1], [1, 7, 2], [2, 6, 3], [3, 5, 4], [4, 4, 5], [0, 8, 1]]) == 4',
    97: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], queries=[[0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2], [0, 9, 2]]) == 10',
    98: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[[0, 4, 2], [5, 9, 2], [2, 7, 2], [0, 9, 1], [0, 9, 1], [0, 9, 1]]) == 6',
    99: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[[0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10], [0, 9, 10]]) == -1',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
