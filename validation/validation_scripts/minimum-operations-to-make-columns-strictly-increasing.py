"""
Validation for LeetCode problem: minimum-operations-to-make-columns-strictly-increasing (question 3402, Easy)

Usage:
    python3 minimum-operations-to-make-columns-strictly-increasing.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minimumOperations'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 84 of the CSV's 93 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [11, 19, 32, 37, 47, 51, 67, 80, 90]
TESTS = {
    0: 'assert candidate(grid=[[5, 5, 5], [5, 5, 5], [5, 5, 5]]) == 9',
    1: 'assert candidate(grid=[[0, 0, 0], [1, 1, 1], [2, 2, 2]]) == 0',
    2: 'assert candidate(grid=[[3, 2, 1], [2, 1, 0], [1, 2, 3]]) == 12',
    3: 'assert candidate(grid=[[10, 20], [15, 25], [12, 30], [8, 35]]) == 13',
    4: 'assert candidate(grid=[[1, 2, 3], [2, 3, 4], [3, 4, 5]]) == 0',
    5: 'assert candidate(grid=[[3, 2], [1, 3], [3, 4], [0, 1]]) == 15',
    6: 'assert candidate(grid=[[1, 1, 1, 1], [2, 1, 1, 1], [3, 2, 1, 1], [4, 3, 2, 1], [5, 4, 3, 2]]) == 20',
    7: 'assert candidate(grid=[[100, 200, 300], [200, 100, 400], [300, 300, 200], [400, 500, 100]]) == 604',
    8: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3], [4, 4, 4, 4, 4], [5, 5, 5, 5, 5]]) == 0',
    9: 'assert candidate(grid=[[100, 90, 80], [90, 80, 70], [80, 70, 60], [70, 60, 50]]) == 198',
    10: 'assert candidate(grid=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]]) == 48',
    12: 'assert candidate(grid=[[10, 10, 10, 10, 10], [9, 9, 9, 9, 9], [8, 8, 8, 8, 8], [7, 7, 7, 7, 7], [6, 6, 6, 6, 6]]) == 100',
    13: 'assert candidate(grid=[[10, 9, 8], [7, 6, 5], [4, 3, 2], [1, 0, 0]]) == 71',
    14: 'assert candidate(grid=[[10, 10, 10], [20, 20, 20], [30, 30, 30], [40, 40, 40], [50, 50, 50], [60, 60, 60]]) == 0',
    15: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 3, 4, 5, 6], [6, 5, 4, 3, 2], [7, 8, 9, 10, 11]]) == 9',
    16: 'assert candidate(grid=[[3, 5, 7], [2, 4, 6], [1, 3, 5], [0, 2, 4]]) == 36',
    17: 'assert candidate(grid=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]]) == 60',
    18: 'assert candidate(grid=[[1, 0, 1, 0, 1], [2, 1, 2, 1, 2], [3, 2, 3, 2, 3], [4, 3, 4, 3, 4]]) == 0',
    20: 'assert candidate(grid=[[2499, 2498, 2497], [2496, 2495, 2494], [2493, 2492, 2491], [2490, 2489, 2488]]) == 72',
    21: 'assert candidate(grid=[[0, 1000], [1000, 0], [500, 1500], [1500, 500]]) == 2503',
    22: 'assert candidate(grid=[[2499, 2499, 2499], [2498, 2498, 2498], [2497, 2497, 2497], [2496, 2496, 2496], [2495, 2495, 2495]]) == 60',
    23: 'assert candidate(grid=[[1, 10, 20], [5, 15, 25], [10, 20, 30], [15, 25, 35]]) == 0',
    24: 'assert candidate(grid=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [6, 7, 8, 9, 10], [10, 9, 8, 7, 6], [11, 12, 13, 14, 15]]) == 18',
    25: 'assert candidate(grid=[[5, 3, 9], [1, 7, 8], [6, 4, 2], [10, 11, 12]]) == 21',
    26: 'assert candidate(grid=[[9, 10, 11], [12, 13, 14], [15, 16, 17], [18, 19, 20], [21, 22, 23]]) == 0',
    27: 'assert candidate(grid=[[1, 10, 100], [2, 20, 200], [3, 30, 300], [4, 40, 400]]) == 0',
    28: 'assert candidate(grid=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19, 20]]) == 0',
    29: 'assert candidate(grid=[[2, 1, 1], [3, 3, 3], [4, 4, 5], [5, 6, 6]]) == 0',
    30: 'assert candidate(grid=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10]]) == 0',
    31: 'assert candidate(grid=[[100, 200], [200, 100], [150, 150], [300, 50], [250, 75]]) == 537',
    33: 'assert candidate(grid=[[9, 8, 7, 6, 5, 4, 3, 2, 1, 0], [0, 9, 8, 7, 6, 5, 4, 3, 2, 1], [1, 0, 9, 8, 7, 6, 5, 4, 3, 2], [2, 1, 0, 9, 8, 7, 6, 5, 4, 3], [3, 2, 1, 0, 9, 8, 7, 6, 5, 4]]) == 100',
    34: 'assert candidate(grid=[[10, 20], [10, 20], [10, 20], [10, 20], [10, 20]]) == 20',
    35: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3], [4, 4, 4, 4, 4, 4], [5, 5, 5, 5, 5, 5]]) == 0',
    36: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], [4, 4, 4, 4, 4, 4, 4, 4, 4, 4]]) == 0',
    38: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [0, 2, 4, 6, 8, 10, 12, 14, 16, 18], [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]]) == 4',
    39: 'assert candidate(grid=[[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 30',
    40: 'assert candidate(grid=[[1, 10, 100], [2, 9, 99], [3, 8, 98], [4, 7, 97], [5, 6, 96]]) == 40',
    41: 'assert candidate(grid=[[1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [2, 1, 0, 0, 0, 0, 0, 0, 0, 0], [3, 2, 1, 0, 0, 0, 0, 0, 0, 0], [4, 3, 2, 1, 0, 0, 0, 0, 0, 0]]) == 44',
    42: 'assert candidate(grid=[[1, 10, 100], [1000, 100, 10], [10, 100, 1000], [100, 10, 1], [1000, 1000, 1000]]) == 3082',
    43: 'assert candidate(grid=[[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20], [3, 5, 7, 9, 11, 13, 15, 17, 19, 21], [4, 6, 8, 10, 12, 14, 16, 18, 20, 22]]) == 0',
    44: 'assert candidate(grid=[[300, 250, 200], [250, 200, 150], [200, 150, 100], [150, 100, 50]]) == 918',
    45: 'assert candidate(grid=[[2499, 2499, 2499], [2498, 2498, 2498], [2497, 2497, 2497], [2496, 2496, 2496]]) == 36',
    46: 'assert candidate(grid=[[100, 200, 300], [300, 200, 100], [250, 150, 50], [10, 10, 10]]) == 1335',
    48: 'assert candidate(grid=[[0, 0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3], [4, 4, 4, 4, 4, 4, 4], [5, 5, 5, 5, 5, 5, 5]]) == 0',
    49: 'assert candidate(grid=[[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7]]) == 0',
    50: 'assert candidate(grid=[[1, 2, 3], [3, 4, 5], [5, 6, 7], [7, 8, 9]]) == 0',
    52: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]]) == 50',
    53: 'assert candidate(grid=[[1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5], [2, 3, 4, 5, 6, 7], [3, 4, 5, 6, 7, 8]]) == 24',
    54: 'assert candidate(grid=[[10, 20, 30, 40, 50], [5, 15, 25, 35, 45], [1, 11, 21, 31, 41], [6, 16, 26, 36, 46]]) == 120',
    55: 'assert candidate(grid=[[10, 10, 10], [9, 9, 9], [8, 8, 8], [7, 7, 7], [6, 6, 6], [5, 5, 5], [4, 4, 4], [3, 3, 3], [2, 2, 2], [1, 1, 1]]) == 270',
    56: 'assert candidate(grid=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 3, 4, 5, 6], [6, 5, 4, 3, 2]]) == 32',
    57: 'assert candidate(grid=[[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], [20, 19, 18, 17, 16, 15, 14, 13, 12, 11]]) == 0',
    58: 'assert candidate(grid=[[2499, 2498, 2497, 2496], [2495, 2494, 2493, 2492], [2491, 2490, 2489, 2488], [2487, 2486, 2485, 2484], [2483, 2482, 2481, 2480]]) == 200',
    59: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1], [1, 2, 2, 2, 2, 2], [1, 2, 3, 3, 3, 3], [1, 2, 3, 4, 4, 4]]) == 10',
    60: 'assert candidate(grid=[[5, 5, 5, 5], [4, 4, 4, 4], [3, 3, 3, 3], [2, 2, 2, 2], [1, 1, 1, 1]]) == 80',
    61: 'assert candidate(grid=[[100, 200, 300], [50, 250, 150], [200, 100, 350], [150, 350, 50]]) == 705',
    62: 'assert candidate(grid=[[100, 200, 300, 400, 500], [250, 250, 250, 250, 250], [500, 400, 300, 200, 100], [1000, 500, 0, 500, 1000]]) == 1362',
    63: 'assert candidate(grid=[[1, 5, 9, 13, 17], [2, 6, 10, 14, 18], [3, 7, 11, 15, 19], [4, 8, 12, 16, 20]]) == 0',
    64: 'assert candidate(grid=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 3, 4, 5, 6], [6, 5, 4, 3, 2], [3, 4, 5, 6, 7]]) == 46',
    65: 'assert candidate(grid=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [10, 9, 8, 7, 6], [15, 14, 13, 12, 11]]) == 10',
    66: 'assert candidate(grid=[[10, 20, 30], [25, 15, 35], [30, 35, 25], [35, 25, 40]]) == 28',
    68: 'assert candidate(grid=[[1000, 999, 998], [999, 998, 997], [998, 997, 996], [997, 996, 995]]) == 36',
    69: 'assert candidate(grid=[[10, 20, 30, 40, 50], [5, 15, 25, 35, 45], [1, 11, 21, 31, 41], [2, 12, 22, 32, 42], [3, 13, 23, 33, 43]]) == 195',
    70: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 3, 5, 7, 9], [9, 7, 5, 3, 1]]) == 32',
    71: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]]) == 0',
    72: 'assert candidate(grid=[[0, 1000], [1000, 0], [500, 500], [250, 750], [750, 250]]) == 4016',
    73: 'assert candidate(grid=[[1, 3, 5, 7, 9], [2, 4, 6, 8, 10], [3, 5, 7, 9, 11], [4, 6, 8, 10, 12]]) == 0',
    74: 'assert candidate(grid=[[500, 500, 500, 500, 500, 500], [1000, 1000, 1000, 1000, 1000, 1000], [1500, 1500, 1500, 1500, 1500, 1500], [2000, 2000, 2000, 2000, 2000, 2000]]) == 0',
    75: 'assert candidate(grid=[[5, 4, 3, 2, 1], [10, 9, 8, 7, 6], [15, 14, 13, 12, 11], [20, 19, 18, 17, 16], [25, 24, 23, 22, 21]]) == 0',
    76: 'assert candidate(grid=[[0, 1, 2, 3, 4, 5], [1, 0, 1, 2, 3, 4], [2, 1, 0, 1, 2, 3], [3, 2, 1, 0, 1, 2], [4, 3, 2, 1, 0, 1], [5, 4, 3, 2, 1, 0]]) == 110',
    77: 'assert candidate(grid=[[100, 200], [150, 150], [200, 100]]) == 153',
    78: 'assert candidate(grid=[[100, 200, 300], [90, 190, 290], [80, 180, 280], [70, 170, 270]]) == 198',
    79: 'assert candidate(grid=[[0, 0], [1, 0], [2, 0], [3, 0], [4, 0], [5, 0]]) == 15',
    81: 'assert candidate(grid=[[2, 3, 4, 5, 6], [1, 1, 1, 1, 1], [6, 5, 4, 3, 2], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]) == 81',
    82: 'assert candidate(grid=[[100, 200, 300], [99, 199, 299], [98, 198, 298], [97, 197, 297]]) == 36',
    83: 'assert candidate(grid=[[0, 0, 0, 0], [1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3], [4, 4, 4, 4], [5, 5, 5, 5], [6, 6, 6, 6], [7, 7, 7, 7], [8, 8, 8, 8], [9, 9, 9, 9]]) == 0',
    84: 'assert candidate(grid=[[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7], [5, 6, 7, 8]]) == 0',
    85: 'assert candidate(grid=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [2, 3, 4, 5, 6, 7, 8, 9, 10, 11], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12], [4, 5, 6, 7, 8, 9, 10, 11, 12, 13]]) == 0',
    86: 'assert candidate(grid=[[1, 2], [2, 1], [3, 4], [4, 3], [5, 6], [6, 5]]) == 6',
    87: 'assert candidate(grid=[[1, 9, 3], [4, 8, 7], [6, 5, 10], [2, 6, 12]]) == 19',
    88: 'assert candidate(grid=[[10, 20, 30], [30, 20, 10], [20, 30, 20], [10, 20, 30], [30, 20, 10]]) == 120',
    89: 'assert candidate(grid=[[0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5]]) == 60',
    91: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]]) == 0',
    92: 'assert candidate(grid=[[1, 5, 3], [4, 2, 6], [7, 8, 9], [10, 11, 12]]) == 4',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
