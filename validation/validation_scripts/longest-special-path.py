"""
Validation for LeetCode problem: longest-special-path (question 3425, Hard)

Usage:
    python3 longest-special-path.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().longestSpecialPath'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import heapq\nimport itertools\nfrom sortedcontainers import SortedList\nimport random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 69 of the CSV's 70 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [17]
TESTS = {
    0: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6]], nums=[1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    1: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [1, 3, 10], [1, 4, 10], [2, 5, 10], [2, 6, 10]], nums=[0, 0, 0, 0, 0, 0, 0]) == [0, 1]',
    2: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [0, 3, 3], [1, 4, 4], [1, 5, 5], [2, 6, 6], [2, 7, 7], [3, 8, 8], [3, 9, 9]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [12, 3]',
    3: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1], [2, 6, 1], [2, 7, 1], [3, 8, 1], [3, 9, 1]], nums=[1, 2, 2, 3, 4, 4, 5, 6, 7, 8]) == [2, 3]',
    4: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1], [3, 8, 1], [4, 9, 1], [4, 10, 1]], nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2]) == [2, 3]',
    5: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1]], nums=[1, 2, 3, 2, 1, 1]) == [1, 2]',
    6: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [0, 3, 10], [1, 4, 10], [1, 5, 10], [2, 6, 10], [2, 7, 10], [3, 8, 10], [3, 9, 10]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1]) == [20, 3]',
    7: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]], nums=[1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    8: 'assert candidate(edges=[[0, 1, 2], [0, 2, 5], [1, 3, 10], [1, 4, 8], [2, 5, 4], [2, 6, 3]], nums=[1, 2, 3, 2, 3, 2, 3]) == [10, 3]',
    9: 'assert candidate(edges=[[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4], [4, 5, 5], [5, 6, 6], [6, 7, 7], [7, 8, 8], [8, 9, 9]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 1]) == [44, 9]',
    10: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1], [3, 8, 1], [4, 9, 1], [4, 10, 1]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    11: 'assert candidate(edges=[[0, 1, 10], [0, 2, 20], [1, 3, 30], [1, 4, 40], [2, 5, 50], [2, 6, 60]], nums=[1, 2, 3, 4, 5, 6, 7]) == [80, 3]',
    12: 'assert candidate(edges=[[0, 1, 5], [1, 2, 10], [1, 3, 10], [3, 4, 10], [3, 5, 10]], nums=[1, 2, 3, 4, 3, 5]) == [25, 4]',
    13: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 4, 1], [2, 5, 1], [3, 6, 1]], nums=[1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    14: 'assert candidate(edges=[[0, 1, 10], [1, 2, 20], [1, 3, 30], [2, 4, 40], [2, 5, 50]], nums=[1, 1, 1, 1, 1, 1]) == [0, 1]',
    15: 'assert candidate(edges=[[0, 1, 3], [0, 2, 4], [1, 3, 5], [1, 4, 6], [2, 5, 7], [2, 6, 8], [3, 7, 9], [3, 8, 10]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == [18, 4]',
    16: 'assert candidate(edges=[[0, 1, 5], [0, 2, 5], [1, 3, 5], [1, 4, 5], [2, 5, 5], [2, 6, 5], [3, 7, 5], [3, 8, 5], [4, 9, 5], [4, 10, 5]], nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2]) == [10, 3]',
    18: 'assert candidate(edges=[[0, 1, 10], [0, 2, 20], [1, 3, 30], [1, 4, 40], [2, 5, 50]], nums=[1, 1, 1, 1, 1, 1]) == [0, 1]',
    19: 'assert candidate(edges=[[0, 1, 2], [0, 2, 2], [0, 3, 2], [1, 4, 2], [1, 5, 2], [2, 6, 2], [3, 7, 2]], nums=[1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    20: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1], [3, 7, 1], [3, 8, 1], [4, 9, 1], [4, 10, 1]], nums=[1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]) == [3, 4]',
    21: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]], nums=[1, 2, 1, 3, 4, 5, 6]) == [2, 3]',
    22: 'assert candidate(edges=[[0, 1, 1000], [0, 2, 500], [2, 3, 1000], [2, 4, 600], [2, 5, 700]], nums=[1, 2, 3, 4, 5, 6]) == [1500, 3]',
    23: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1], [2, 6, 1], [3, 7, 1]], nums=[1, 2, 3, 4, 5, 6, 7, 8]) == [2, 3]',
    24: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6]], nums=[1, 2, 3, 1, 2, 1, 2]) == [8, 3]',
    25: 'assert candidate(edges=[[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4], [4, 5, 5]], nums=[1, 2, 3, 4, 5, 6]) == [15, 6]',
    26: 'assert candidate(edges=[[0, 1, 4], [0, 2, 6], [1, 3, 8], [1, 4, 10], [2, 5, 12], [2, 6, 14]], nums=[7, 6, 5, 4, 3, 2, 1]) == [20, 3]',
    27: 'assert candidate(edges=[[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], nums=[1, 2, 3, 4, 5]) == [4, 5]',
    28: 'assert candidate(edges=[[0, 1, 100], [0, 2, 200], [0, 3, 300], [1, 4, 400], [1, 5, 500], [2, 6, 600], [2, 7, 700], [3, 8, 800], [3, 9, 900]], nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == [1200, 3]',
    29: 'assert candidate(edges=[[0, 1, 10], [0, 2, 5], [1, 3, 2], [1, 4, 4], [2, 5, 3], [2, 6, 6]], nums=[5, 2, 3, 1, 4, 6, 2]) == [14, 3]',
    30: 'assert candidate(edges=[[0, 1, 10], [0, 2, 20], [1, 3, 30], [1, 4, 40], [2, 5, 50], [2, 6, 60]], nums=[10, 20, 30, 40, 50, 60, 70]) == [80, 3]',
    31: 'assert candidate(edges=[[0, 1, 10], [1, 2, 10], [1, 3, 10], [2, 4, 10], [2, 5, 10], [3, 6, 10]], nums=[1, 2, 3, 2, 3, 2, 3]) == [20, 3]',
    32: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [0, 3, 3], [1, 4, 4], [1, 5, 5], [2, 6, 6], [2, 7, 7], [3, 8, 8], [3, 9, 9]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    33: 'assert candidate(edges=[[0, 1, 5], [0, 2, 7], [1, 3, 2], [1, 4, 8], [2, 5, 3], [2, 6, 9]], nums=[3, 2, 1, 2, 3, 1, 2]) == [16, 3]',
    34: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6]], nums=[1, 2, 2, 3, 4, 5, 6]) == [8, 3]',
    35: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [0, 3, 3], [3, 4, 4], [4, 5, 5]], nums=[1, 2, 3, 1, 2, 1]) == [5, 2]',
    36: 'assert candidate(edges=[[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 4, 4]], nums=[1, 2, 3, 4, 5]) == [10, 5]',
    37: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]], nums=[1, 2, 3, 2, 3, 4, 5]) == [2, 3]',
    38: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [0, 3, 10], [1, 4, 10], [1, 5, 10], [2, 6, 10], [2, 7, 10], [3, 8, 10], [3, 9, 10]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [20, 3]',
    39: 'assert candidate(edges=[[0, 1, 1], [1, 2, 2], [2, 3, 3], [0, 4, 1], [4, 5, 2]], nums=[1, 2, 3, 4, 5, 6]) == [6, 4]',
    40: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [0, 3, 10], [1, 4, 10], [1, 5, 10], [2, 6, 10], [2, 7, 10], [3, 8, 10], [3, 9, 10]], nums=[1, 2, 3, 4, 2, 3, 4, 2, 3, 4]) == [20, 3]',
    41: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [1, 3, 10], [1, 4, 10], [2, 5, 10], [2, 6, 10]], nums=[1, 2, 3, 1, 2, 3, 1]) == [10, 2]',
    42: 'assert candidate(edges=[[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1], [8, 9, 1]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    43: 'assert candidate(edges=[[0, 1, 2], [1, 2, 3], [1, 3, 5], [1, 4, 4], [2, 5, 6]], nums=[2, 1, 2, 1, 3, 1]) == [6, 2]',
    44: 'assert candidate(edges=[[0, 1, 2], [0, 2, 3], [1, 3, 4], [1, 4, 5], [2, 5, 6], [2, 6, 7]], nums=[1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    45: 'assert candidate(edges=[[0, 1, 3], [1, 2, 2], [0, 3, 5], [3, 4, 4], [4, 5, 6]], nums=[3, 2, 1, 3, 2, 1]) == [10, 3]',
    46: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1], [2, 6, 1], [2, 7, 1], [3, 8, 1], [3, 9, 1], [4, 10, 1], [4, 11, 1], [5, 12, 1], [5, 13, 1], [6, 14, 1], [6, 15, 1], [7, 16, 1], [7, 17, 1], [8, 18, 1], [8, 19, 1], [9, 20, 1], [9, 21, 1]], nums=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6]) == [2, 3]',
    47: 'assert candidate(edges=[[0, 1, 2], [0, 2, 3], [1, 3, 4], [1, 4, 5], [2, 5, 6], [2, 6, 7]], nums=[1, 2, 3, 4, 5, 6, 7]) == [10, 3]',
    48: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]], nums=[1, 2, 3, 4, 5, 6, 7]) == [2, 3]',
    49: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1]], nums=[1, 2, 3, 4, 5, 6]) == [1, 2]',
    50: 'assert candidate(edges=[[0, 1, 2], [0, 2, 2], [0, 3, 2], [1, 4, 2], [1, 5, 2], [2, 6, 2], [3, 7, 2]], nums=[1, 2, 1, 2, 1, 2, 1, 2]) == [2, 2]',
    51: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]], nums=[1, 1, 1, 1, 1]) == [0, 1]',
    52: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6]], nums=[1, 2, 3, 2, 3, 2, 3]) == [7, 3]',
    53: 'assert candidate(edges=[[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 7, 1], [7, 8, 1]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == [8, 9]',
    54: 'assert candidate(edges=[[0, 1, 2], [0, 2, 3], [1, 3, 1], [1, 4, 2], [2, 5, 1], [2, 6, 1], [5, 7, 1], [5, 8, 1]], nums=[1, 2, 3, 2, 3, 4, 4, 5, 5]) == [5, 4]',
    55: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [0, 3, 10], [1, 4, 10], [1, 5, 10], [2, 6, 10], [3, 7, 10]], nums=[1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    56: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6]], nums=[1, 2, 3, 4, 5, 6, 7]) == [8, 3]',
    57: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1], [0, 9, 1]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [1, 2]',
    58: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [0, 3, 3], [1, 4, 1], [1, 5, 2], [2, 6, 1], [2, 7, 2], [3, 8, 1], [3, 9, 2]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    59: 'assert candidate(edges=[[0, 1, 1], [0, 2, 1], [1, 3, 1], [1, 4, 1], [2, 5, 1], [2, 6, 1]], nums=[1, 2, 3, 1, 2, 3, 1]) == [1, 2]',
    60: 'assert candidate(edges=[[0, 1, 5], [0, 2, 5], [1, 3, 5], [1, 4, 5], [2, 5, 5]], nums=[1, 1, 1, 1, 1, 1]) == [0, 1]',
    61: 'assert candidate(edges=[[0, 1, 10], [0, 2, 15], [1, 3, 5], [1, 4, 10], [2, 5, 20]], nums=[1, 2, 3, 4, 5, 6]) == [35, 3]',
    62: 'assert candidate(edges=[[0, 1, 100], [1, 2, 100], [2, 3, 100], [3, 4, 100], [4, 5, 100]], nums=[1, 2, 3, 4, 5, 6]) == [500, 6]',
    63: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [0, 3, 3], [1, 4, 4], [1, 5, 5], [2, 6, 6], [3, 7, 7]], nums=[1, 2, 3, 4, 5, 6, 7, 8]) == [10, 3]',
    64: 'assert candidate(edges=[[0, 1, 10], [0, 2, 10], [0, 3, 10], [1, 4, 10], [1, 5, 10], [2, 6, 10], [2, 7, 10], [3, 8, 10], [3, 9, 10]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    65: 'assert candidate(edges=[[1, 0, 8]], nums=[2, 2]) == [0, 1]',
    66: 'assert candidate(edges=[[0, 1, 1], [1, 2, 2], [1, 3, 2], [2, 4, 3], [2, 5, 3], [3, 6, 4], [3, 7, 4], [4, 8, 5], [4, 9, 5], [5, 10, 6], [5, 11, 6]], nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    67: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 1], [1, 4, 2], [2, 5, 1], [2, 6, 2], [3, 7, 1], [3, 8, 2], [4, 9, 1], [4, 10, 2]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == [5, 4]',
    68: 'assert candidate(edges=[[0, 1, 5], [0, 2, 3], [1, 3, 2], [1, 4, 7], [2, 5, 1], [2, 6, 4]], nums=[1, 1, 1, 1, 1, 1, 1]) == [0, 1]',
    69: 'assert candidate(edges=[[0, 1, 1], [0, 2, 2], [1, 3, 3], [1, 4, 4], [2, 5, 5], [2, 6, 6], [3, 7, 7], [3, 8, 8], [4, 9, 9], [4, 10, 10], [5, 11, 11], [5, 12, 12], [6, 13, 13], [6, 14, 14]], nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == [22, 4]',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
