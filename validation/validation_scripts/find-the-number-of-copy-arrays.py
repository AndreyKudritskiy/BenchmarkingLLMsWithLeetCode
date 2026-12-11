"""
Validation for LeetCode problem: find-the-number-of-copy-arrays (question 3468, Medium)

Usage:
    python3 find-the-number-of-copy-arrays.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().countArrays'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 101 of the CSV's 106 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [23, 25, 41, 67, 87]
TESTS = {
    0: 'assert candidate(original=[1, 2, 3, 4], bounds=[[1, 10], [2, 9], [3, 8], [4, 7]]) == 4',
    1: 'assert candidate(original=[3, 5, 7, 9], bounds=[[2, 4], [4, 6], [6, 8], [8, 10]]) == 3',
    2: 'assert candidate(original=[10, 11, 12, 13], bounds=[[8, 10], [9, 11], [10, 12], [11, 13]]) == 3',
    3: 'assert candidate(original=[5, 7, 9, 11], bounds=[[4, 6], [6, 8], [8, 10], [10, 12]]) == 3',
    4: 'assert candidate(original=[2, 2, 2, 2], bounds=[[1, 3], [1, 3], [1, 3], [1, 3]]) == 3',
    5: 'assert candidate(original=[3, 2, 1], bounds=[[1, 3], [1, 3], [1, 3]]) == 1',
    6: 'assert candidate(original=[5, 6, 7, 8], bounds=[[5, 5], [6, 6], [7, 7], [8, 8]]) == 1',
    7: 'assert candidate(original=[5, 6, 7, 8], bounds=[[3, 5], [4, 6], [5, 7], [6, 8]]) == 3',
    8: 'assert candidate(original=[1, 3, 5, 7], bounds=[[1, 2], [3, 4], [5, 6], [7, 8]]) == 2',
    9: 'assert candidate(original=[1, 3, 2, 4], bounds=[[1, 3], [2, 4], [1, 3], [2, 4]]) == 1',
    10: 'assert candidate(original=[3, 2, 1, 2], bounds=[[1, 3], [2, 4], [1, 3], [2, 4]]) == 1',
    11: 'assert candidate(original=[1, 5, 9, 13], bounds=[[1, 4], [5, 8], [9, 12], [13, 16]]) == 4',
    12: 'assert candidate(original=[1, 2, 3, 4], bounds=[[1, 2], [2, 3], [3, 4], [4, 5]]) == 2',
    13: 'assert candidate(original=[3, 2, 1, 4], bounds=[[1, 5], [1, 5], [1, 5], [1, 5]]) == 2',
    14: 'assert candidate(original=[4, 3, 2, 1], bounds=[[2, 5], [2, 5], [2, 5], [2, 5]]) == 1',
    15: 'assert candidate(original=[5, 5, 5, 5], bounds=[[1, 5], [1, 5], [1, 5], [1, 5]]) == 5',
    16: 'assert candidate(original=[1, 2, 1, 2], bounds=[[1, 1], [2, 3], [3, 3], [2, 3]]) == 0',
    17: 'assert candidate(original=[100, 200, 150, 250, 300], bounds=[[50, 150], [100, 250], [100, 200], [150, 300], [200, 350]]) == 101',
    18: 'assert candidate(original=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], bounds=[[1, 3], [1, 3], [1, 3], [1, 3], [1, 3], [1, 3], [1, 3], [1, 3], [1, 3], [1, 3]]) == 3',
    19: 'assert candidate(original=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], bounds=[[1, 2], [1, 2], [2, 3], [2, 3], [3, 4], [3, 4], [4, 5], [4, 5], [5, 6], [5, 6]]) == 2',
    20: 'assert candidate(original=[10, 20, 30, 40, 50], bounds=[[5, 15], [15, 25], [25, 35], [35, 45], [45, 55]]) == 11',
    21: 'assert candidate(original=[10, 9, 8, 7, 6], bounds=[[5, 10], [5, 10], [5, 10], [5, 10], [5, 10]]) == 2',
    22: 'assert candidate(original=[5, 7, 9, 11, 13], bounds=[[3, 6], [5, 8], [7, 10], [9, 12], [11, 14]]) == 4',
    24: 'assert candidate(original=[9, 7, 5, 3, 1], bounds=[[5, 10], [3, 8], [1, 6], [2, 7], [1, 4]]) == 2',
    26: 'assert candidate(original=[10, 20, 30, 40], bounds=[[5, 15], [15, 25], [25, 35], [35, 45]]) == 11',
    27: 'assert candidate(original=[1, 3, 6, 10, 15], bounds=[[1, 10], [2, 11], [5, 14], [9, 18], [14, 23]]) == 9',
    28: 'assert candidate(original=[10, 20, 10, 20, 10], bounds=[[5, 15], [15, 25], [5, 15], [15, 25], [5, 15]]) == 11',
    29: 'assert candidate(original=[1, 2, 2, 1, 2], bounds=[[1, 3], [2, 3], [2, 3], [1, 3], [2, 3]]) == 2',
    30: 'assert candidate(original=[1, 4, 9, 16, 25], bounds=[[1, 10], [4, 15], [9, 20], [16, 25], [25, 30]]) == 6',
    31: 'assert candidate(original=[5, 6, 7, 8, 9], bounds=[[3, 5], [4, 6], [5, 7], [6, 8], [7, 9]]) == 3',
    32: 'assert candidate(original=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], bounds=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19, 20]]) == 2',
    33: 'assert candidate(original=[10, 9, 8, 7, 6], bounds=[[5, 10], [4, 9], [3, 8], [2, 7], [1, 6]]) == 6',
    34: 'assert candidate(original=[1, 2, 2, 2, 3, 4, 4, 4, 5, 6], bounds=[[1, 1], [2, 2], [2, 2], [2, 2], [3, 3], [4, 4], [4, 4], [4, 4], [5, 5], [6, 6]]) == 1',
    35: 'assert candidate(original=[1, 3, 5, 7, 9, 11], bounds=[[1, 2], [2, 4], [4, 6], [6, 8], [8, 10], [10, 12]]) == 2',
    36: 'assert candidate(original=[10, 20, 30, 40], bounds=[[5, 15], [15, 25], [25, 35], [35, 45]]) == 11',
    37: 'assert candidate(original=[10, 15, 20, 25, 30], bounds=[[8, 12], [13, 17], [18, 22], [23, 27], [28, 32]]) == 5',
    38: 'assert candidate(original=[1, 1, 1, 1, 1], bounds=[[1, 1], [1, 1], [1, 1], [1, 1], [1, 1]]) == 1',
    39: 'assert candidate(original=[10, 20, 30, 40], bounds=[[5, 15], [15, 25], [25, 35], [35, 45]]) == 11',
    40: 'assert candidate(original=[3, 6, 12, 24, 48], bounds=[[2, 4], [5, 7], [11, 13], [23, 25], [47, 49]]) == 3',
    42: 'assert candidate(original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], bounds=[[1, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 8], [7, 9], [8, 10], [9, 11], [10, 12]]) == 3',
    43: 'assert candidate(original=[10, 15, 20, 25, 30], bounds=[[5, 10], [10, 15], [15, 20], [20, 25], [25, 30]]) == 6',
    44: 'assert candidate(original=[5, 4, 3, 2, 1], bounds=[[1, 10], [1, 10], [1, 10], [1, 10], [1, 10]]) == 6',
    45: 'assert candidate(original=[100, 99, 98, 97, 96], bounds=[[95, 105], [94, 104], [93, 103], [92, 102], [91, 101]]) == 11',
    46: 'assert candidate(original=[1, 1, 1, 1, 1], bounds=[[1, 2], [1, 2], [1, 2], [1, 2], [1, 2]]) == 2',
    47: 'assert candidate(original=[1000000000, 1000000000, 1000000000, 1000000000], bounds=[[1, 1000000000], [1, 1000000000], [1, 1000000000], [1, 1000000000]]) == 1000000000',
    48: 'assert candidate(original=[1, 2, 4, 8, 16], bounds=[[1, 3], [2, 5], [4, 7], [8, 11], [16, 19]]) == 3',
    49: 'assert candidate(original=[1, 2, 3, 2, 1], bounds=[[1, 3], [2, 4], [3, 5], [2, 4], [1, 3]]) == 3',
    50: 'assert candidate(original=[1, 4, 7, 10], bounds=[[1, 5], [3, 8], [6, 11], [9, 14]]) == 5',
    51: 'assert candidate(original=[1, 10, 100, 1000, 10000], bounds=[[1, 5], [5, 50], [50, 500], [500, 5000], [5000, 50000]]) == 5',
    52: 'assert candidate(original=[1, 1, 2, 2], bounds=[[1, 2], [1, 2], [1, 2], [1, 2]]) == 1',
    53: 'assert candidate(original=[1, 2, 3, 2, 1], bounds=[[1, 2], [2, 3], [3, 4], [2, 3], [1, 2]]) == 2',
    54: 'assert candidate(original=[1, 3, 5, 7], bounds=[[1, 10], [3, 12], [5, 14], [7, 16]]) == 10',
    55: 'assert candidate(original=[1, 1, 1, 1, 1, 1], bounds=[[1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1]]) == 1',
    56: 'assert candidate(original=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], bounds=[[1, 20], [10, 30], [20, 40], [30, 50], [40, 60], [50, 70], [60, 80], [70, 90], [80, 100], [90, 110]]) == 20',
    57: 'assert candidate(original=[2, 4, 6, 8, 10, 12], bounds=[[1, 3], [3, 5], [5, 7], [7, 9], [9, 11], [11, 13]]) == 3',
    58: 'assert candidate(original=[9, 8, 9, 8, 9, 8, 9, 8, 9, 8], bounds=[[7, 11], [7, 11], [7, 11], [7, 11], [7, 11], [7, 11], [7, 11], [7, 11], [7, 11], [7, 11]]) == 4',
    59: 'assert candidate(original=[1, 2, 4, 8, 16], bounds=[[1, 32], [2, 32], [4, 32], [8, 32], [16, 32]]) == 17',
    60: 'assert candidate(original=[1, 3, 5, 7, 9], bounds=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]) == 2',
    61: 'assert candidate(original=[1, 2, 3, 4, 5], bounds=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]) == 1',
    62: 'assert candidate(original=[10, 15, 20, 25, 30], bounds=[[5, 12], [10, 17], [15, 22], [20, 27], [25, 32]]) == 8',
    63: 'assert candidate(original=[5, 4, 3, 2], bounds=[[2, 6], [2, 6], [2, 6], [2, 6]]) == 2',
    64: 'assert candidate(original=[1, 2, 3, 2, 1], bounds=[[1, 2], [2, 3], [3, 4], [2, 3], [1, 2]]) == 2',
    65: 'assert candidate(original=[5, 1, 5, 1, 5], bounds=[[3, 7], [1, 5], [3, 7], [1, 5], [3, 7]]) == 3',
    66: 'assert candidate(original=[1, 2, 1, 2, 1], bounds=[[1, 2], [2, 3], [1, 2], [2, 3], [1, 2]]) == 2',
    68: 'assert candidate(original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], bounds=[[1, 10], [2, 11], [3, 12], [4, 13], [5, 14], [6, 15], [7, 16], [8, 17], [9, 18], [10, 19]]) == 10',
    69: 'assert candidate(original=[5, 7, 9, 11, 13], bounds=[[4, 6], [6, 8], [8, 10], [10, 12], [12, 14]]) == 3',
    70: 'assert candidate(original=[1, 2, 3, 4, 5], bounds=[[1, 10], [2, 11], [3, 12], [4, 13], [5, 14]]) == 10',
    71: 'assert candidate(original=[2, 4, 6, 8, 10], bounds=[[1, 3], [3, 5], [5, 7], [7, 9], [9, 11]]) == 3',
    72: 'assert candidate(original=[1, 1, 1, 1, 1, 1, 1], bounds=[[1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1]]) == 1',
    73: 'assert candidate(original=[1, 3, 5, 7, 9], bounds=[[1, 2], [2, 4], [3, 5], [5, 7], [6, 8]]) == 0',
    74: 'assert candidate(original=[1, 10, 1, 10, 1], bounds=[[1, 5], [6, 15], [1, 5], [6, 15], [1, 5]]) == 5',
    75: 'assert candidate(original=[100, 200, 100, 200], bounds=[[50, 150], [150, 250], [50, 150], [150, 250]]) == 101',
    76: 'assert candidate(original=[1, 2, 1, 2, 1, 2, 1, 2], bounds=[[1, 1], [2, 3], [1, 1], [2, 3], [1, 1], [2, 3], [1, 1], [2, 3]]) == 1',
    77: 'assert candidate(original=[1, 1, 1, 1, 1], bounds=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]) == 0',
    78: 'assert candidate(original=[1, 2, 1, 2, 1], bounds=[[1, 3], [2, 4], [1, 3], [2, 4], [1, 3]]) == 3',
    79: 'assert candidate(original=[5, 3, 1], bounds=[[1, 5], [2, 5], [3, 5]]) == 0',
    80: 'assert candidate(original=[1, 4, 9, 16, 25, 36, 49, 64, 81, 100], bounds=[[1, 20], [3, 30], [7, 40], [15, 50], [24, 60], [35, 70], [46, 80], [57, 90], [68, 100], [79, 110]]) == 11',
    81: 'assert candidate(original=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], bounds=[[5, 15], [15, 25], [25, 35], [35, 45], [45, 55], [55, 65], [65, 75], [75, 85], [85, 95], [95, 105]]) == 11',
    82: 'assert candidate(original=[1, 3, 2, 4], bounds=[[1, 3], [2, 4], [1, 3], [3, 5]]) == 2',
    83: 'assert candidate(original=[9, 7, 5, 3, 1], bounds=[[1, 10], [2, 9], [3, 8], [4, 7], [5, 6]]) == 0',
    84: 'assert candidate(original=[1, 3, 6, 10, 15], bounds=[[1, 3], [2, 6], [5, 10], [9, 15], [14, 20]]) == 3',
    85: 'assert candidate(original=[1, 3, 6, 10, 15], bounds=[[1, 2], [3, 5], [6, 8], [9, 12], [13, 15]]) == 1',
    86: 'assert candidate(original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], bounds=[[1, 10], [2, 11], [3, 12], [4, 13], [5, 14], [6, 15], [7, 16], [8, 17], [9, 18], [10, 19]]) == 10',
    88: 'assert candidate(original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], bounds=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11]]) == 2',
    89: 'assert candidate(original=[1, 3, 5, 7], bounds=[[1, 5], [3, 7], [5, 9], [7, 11]]) == 5',
    90: 'assert candidate(original=[1, 3, 5, 7, 9], bounds=[[1, 2], [2, 4], [4, 6], [6, 8], [8, 10]]) == 2',
    91: 'assert candidate(original=[1, 3, 2, 4, 3], bounds=[[1, 3], [2, 4], [1, 3], [2, 4], [1, 3]]) == 1',
    92: 'assert candidate(original=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], bounds=[[5, 15], [15, 25], [25, 35], [35, 45], [45, 55], [55, 65], [65, 75], [75, 85], [85, 95], [95, 105]]) == 11',
    93: 'assert candidate(original=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], bounds=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11]]) == 2',
    94: 'assert candidate(original=[5, 6, 7, 8, 9, 10], bounds=[[1, 10], [2, 11], [3, 12], [4, 13], [5, 14], [6, 15]]) == 10',
    95: 'assert candidate(original=[10, 9, 8, 7, 6], bounds=[[5, 15], [5, 15], [5, 15], [5, 15], [5, 15]]) == 7',
    96: 'assert candidate(original=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], bounds=[[1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1], [1, 1]]) == 1',
    97: 'assert candidate(original=[5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5], bounds=[[1, 15], [2, 16], [3, 17], [4, 18], [5, 19], [6, 20], [5, 19], [4, 18], [3, 17], [2, 16], [1, 15]]) == 15',
    98: 'assert candidate(original=[5, 5, 5, 5, 5], bounds=[[1, 10], [1, 10], [1, 10], [1, 10], [1, 10]]) == 10',
    99: 'assert candidate(original=[100, 90, 80, 70, 60], bounds=[[80, 120], [70, 110], [60, 100], [50, 90], [40, 80]]) == 41',
    100: 'assert candidate(original=[5, 4, 3, 2, 1], bounds=[[1, 10], [1, 10], [1, 10], [1, 10], [1, 10]]) == 6',
    101: 'assert candidate(original=[10, 20, 30, 40, 50], bounds=[[5, 15], [15, 25], [25, 35], [35, 45], [45, 55]]) == 11',
    102: 'assert candidate(original=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], bounds=[[1, 10], [1, 10], [1, 10], [1, 10], [1, 10], [1, 10], [1, 10], [1, 10], [1, 10], [1, 10]]) == 10',
    103: 'assert candidate(original=[1, 2, 1, 2, 1], bounds=[[1, 3], [2, 4], [1, 3], [2, 4], [1, 3]]) == 3',
    104: 'assert candidate(original=[100, 200, 300, 200, 100], bounds=[[50, 150], [150, 250], [250, 350], [150, 250], [50, 150]]) == 101',
    105: 'assert candidate(original=[1, 10, 20, 30, 40, 50, 60, 70, 80, 90], bounds=[[1, 11], [10, 21], [20, 31], [30, 41], [40, 51], [50, 61], [60, 71], [70, 81], [80, 91], [90, 101]]) == 11',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
