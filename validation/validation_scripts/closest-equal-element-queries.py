"""
Validation for LeetCode problem: closest-equal-element-queries (question 3488, Medium)

Usage:
    python3 closest-equal-element-queries.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().solveQueries'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 79 of the CSV's 93 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [17, 22, 27, 29, 40, 43, 46, 55, 57, 59, 62, 74, 78, 90]
TESTS = {
    0: 'assert candidate(nums=[1, 3, 1, 4, 1, 3, 2], queries=[0, 3, 5]) == [2, -1, 3]',
    1: 'assert candidate(nums=[1, 2, 3, 4], queries=[0, 1, 2, 3]) == [-1, -1, -1, -1]',
    2: 'assert candidate(nums=[1000000, 1000000, 1000000], queries=[0, 1, 2]) == [1, 1, 1]',
    3: 'assert candidate(nums=[5, 1, 5, 2, 5, 3, 5, 4], queries=[2, 4, 6, 0]) == [2, 2, 2, 2]',
    4: 'assert candidate(nums=[10, 20, 30, 40, 50, 10, 20], queries=[0, 1, 2, 3, 4, 5, 6]) == [2, 2, -1, -1, -1, 2, 2]',
    5: 'assert candidate(nums=[6, 5, 4, 3, 2, 1], queries=[0, 1, 2, 3, 4, 5]) == [-1, -1, -1, -1, -1, -1]',
    6: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[0, 9, 5]) == [-1, -1, -1]',
    7: 'assert candidate(nums=[10, 10, 10, 10], queries=[0, 1, 2, 3]) == [1, 1, 1, 1]',
    8: 'assert candidate(nums=[2, 1, 3, 1, 2], queries=[0, 1, 2, 3, 4]) == [1, 2, -1, 2, 1]',
    9: 'assert candidate(nums=[5, 1, 5, 1, 5, 1], queries=[2, 4, 1, 3]) == [2, 2, 2, 2]',
    10: 'assert candidate(nums=[5, 5, 5, 5, 5], queries=[0, 1, 2, 3, 4]) == [1, 1, 1, 1, 1]',
    11: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1]',
    12: 'assert candidate(nums=[1, 2, 3, 2, 1], queries=[0, 1, 2, 3, 4]) == [1, 2, -1, 2, 1]',
    13: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    14: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    15: 'assert candidate(nums=[1, 3, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == [3, 2, 3, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2]',
    16: 'assert candidate(nums=[7, 8, 9, 7, 10, 11, 12, 9, 13, 14, 7, 15, 16, 17, 8, 18], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == [3, 3, 5, 3, -1, -1, -1, 5, -1, -1, 6, -1, -1, -1, 3, -1]',
    18: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    19: 'assert candidate(nums=[31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    20: 'assert candidate(nums=[10, 20, 30, 40, 50, 10, 20, 30, 40, 50, 10, 20, 30, 40, 50], queries=[0, 5, 10]) == [5, 5, 5]',
    21: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 1, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    23: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6, 5, 4], queries=[0, 5, 10]) == [6, 6, 6]',
    24: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    25: 'assert candidate(nums=[10, 20, 10, 30, 10, 40, 10, 50, 10, 60], queries=[0, 2, 4, 6, 8]) == [2, 2, 2, 2, 2]',
    26: 'assert candidate(nums=[7, 8, 9, 7, 6, 7, 8, 9, 7, 6], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, 5, 5, 2, 5, 2, 5, 5, 2, 5]',
    28: 'assert candidate(nums=[5, 6, 5, 6, 5, 6, 5, 6, 5, 6], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]',
    30: 'assert candidate(nums=[7, 8, 9, 7, 10, 8, 9, 7], queries=[0, 1, 2, 3, 4, 5, 6, 7]) == [1, 4, 4, 3, -1, 4, 4, 1]',
    31: 'assert candidate(nums=[10, 20, 30, 40, 50, 10, 20, 30, 40, 50, 10, 20, 30, 40, 50], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]) == [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]',
    32: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7], queries=[0, 9, 18, 10, 19, 1, 11, 2, 12]) == [3, 9, 3, 9, 3, 3, 9, 3, 9]',
    33: 'assert candidate(nums=[5, 6, 7, 8, 9, 5, 6, 7, 8, 9, 5, 6, 7, 8, 9], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]) == [5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]',
    34: 'assert candidate(nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3], queries=[0, 3, 6, 9, 1, 4, 7, 10, 2, 5, 8, 11]) == [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]',
    35: 'assert candidate(nums=[100, 200, 100, 300, 100, 200, 100, 400, 100, 200], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, 2, 2, -1, 2, 4, 2, -1, 2, 2]',
    36: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    37: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7], queries=[0, 1, 2, 3, 4, 5, 6]) == [1, 1, 1, 1, 1, 1, 1]',
    38: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]) == [5, 5, 5, 5, 5, -1, -1, -1, -1, 5, 5, 5, 5, 5]',
    39: 'assert candidate(nums=[1000000, 999999, 999998, 999997, 999996, 999995, 1000000, 999999, 999998, 999997], queries=[0, 4, 8]) == [4, -1, 4]',
    41: 'assert candidate(nums=[5, 3, 5, 3, 5, 3, 5, 3, 5, 3], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]',
    42: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9], queries=[0, 5, 10, 15]) == [9, 9, 9, 9]',
    44: 'assert candidate(nums=[1, 2, 1, 3, 1, 4, 1, 5, 1, 6], queries=[0, 2, 4, 6, 8]) == [2, 2, 2, 2, 2]',
    45: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 100, 200, 300], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == [3, 3, 3, -1, -1, -1, -1, -1, -1, 3, 3, 3]',
    47: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 100], queries=[0, 10, 5, 3, 8]) == [1, 1, -1, -1, -1]',
    48: 'assert candidate(nums=[10, 20, 30, 10, 20, 30, 10, 20, 30, 10, 20, 30], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]',
    49: 'assert candidate(nums=[1, 2, 1, 3, 1, 4, 1, 5, 1, 6, 1], queries=[0, 2, 4, 6, 8, 10]) == [1, 2, 2, 2, 2, 1]',
    50: 'assert candidate(nums=[4, 5, 6, 7, 8, 9, 10, 4, 5, 6, 7, 8, 9, 10, 4, 5, 6, 7, 8, 9, 10], queries=[0, 4, 8, 12, 16, 20]) == [7, 7, 7, 7, 7, 7]',
    51: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 1, 1, 1], queries=[0, 4, 8, 12, 16]) == [1, 1, 1, 1, 1]',
    52: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    53: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 10, 20, 30, 40, 50], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]) == [5, 5, 5, 5, 5, -1, -1, -1, -1, -1, 5, 5, 5, 5, 5]',
    54: 'assert candidate(nums=[1, 2, 3, 4, 1, 2, 3, 4, 1, 2], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, 2, 4, 4, 4, 4, 4, 4, 2, 2]',
    56: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    58: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3], queries=[0, 2, 4, 6, 8, 10]) == [1, 1, 1, 1, 1, 1]',
    60: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    61: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1, 2], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [2, 2, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 2, 2]',
    63: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    64: 'assert candidate(nums=[19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    65: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6, 5, 4, 3, 2, 1, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[0, 10, 20, 5, 15]) == [9, 9, 9, 9, 9]',
    66: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8]) == [1, 1, 1, 1, 1, 1, 1, 1, 1]',
    67: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    68: 'assert candidate(nums=[7, 8, 9, 7, 10, 11, 9, 12, 7], queries=[0, 3, 6, 8]) == [1, 3, 4, 1]',
    69: 'assert candidate(nums=[1000000, 999999, 999998, 999997, 999996, 1000000, 999999, 999998, 999997, 999996], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]',
    70: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    71: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 1, 1], queries=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    72: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], queries=[0, 5, 10, 15, 19]) == [-1, -1, -1, -1, -1]',
    73: 'assert candidate(nums=[5, 3, 8, 3, 5, 8, 5, 3, 8, 3, 5, 8], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == [2, 2, 3, 2, 2, 3, 2, 2, 3, 2, 2, 3]',
    75: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, -1, -1, -1, -1, -1, -1, -1, -1, 1]',
    76: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    77: 'assert candidate(nums=[2, 3, 2, 2, 2, 3, 3, 2, 2, 2, 3], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [2, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2]',
    79: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7]) == [1, 1, 1, 1, 1, 1, 1, 1]',
    80: 'assert candidate(nums=[1, 2, 3, 4, 5, 1, 2, 3, 4, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]',
    81: 'assert candidate(nums=[30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10]',
    82: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [2, 2, -1, 2, 4, -1, -1, -1, 2, 2, 2]',
    83: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    84: 'assert candidate(nums=[9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    85: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    86: 'assert candidate(nums=[1, 2, 1, 3, 1, 4, 1, 5, 1, 6], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [2, -1, 2, -1, 2, -1, 2, -1, 2, -1]',
    87: 'assert candidate(nums=[7, 1, 7, 1, 7, 1, 7, 1, 7, 1, 7, 1, 7, 1, 7, 1, 7, 1, 7, 1], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]',
    88: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]) == [-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]',
    89: 'assert candidate(nums=[1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5], queries=[0, 5, 10]) == [5, 5, 5]',
    91: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 1, 2, 3, 4, 5], queries=[0, 20, 21, 22, 23]) == [5, 5, 5, 5, 5]',
    92: 'assert candidate(nums=[1, 2, 3, 4, 5, 1, 2, 3, 4, 5], queries=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
