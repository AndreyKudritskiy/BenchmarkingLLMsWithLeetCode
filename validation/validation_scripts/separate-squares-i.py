"""
Validation for LeetCode problem: separate-squares-i (question 3453, Medium)

Usage:
    python3 separate-squares-i.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().separateSquares'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 95 of the CSV's 107 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [20, 34, 37, 42, 45, 51, 57, 60, 66, 75, 82, 96]
TESTS = {
    0: 'assert candidate(squares=[[0, 0, 10], [5, 5, 10], [10, 10, 10]]) == 10.0',
    1: 'assert candidate(squares=[[0, 0, 4], [2, 2, 2], [4, 4, 1]]) == 2.4166666666666665',
    2: 'assert candidate(squares=[[0, 0, 3], [3, 3, 3], [6, 6, 3]]) == 4.5',
    3: 'assert candidate(squares=[[0, 0, 3], [3, 3, 3]]) == 3.0',
    4: 'assert candidate(squares=[[0, 0, 5], [5, 5, 5], [2, 2, 2], [3, 3, 3]]) == 4.5625',
    5: 'assert candidate(squares=[[5, 5, 5], [10, 10, 5], [15, 15, 5]]) == 12.5',
    6: 'assert candidate(squares=[[1, 1, 2], [2, 2, 2], [3, 3, 2]]) == 3.0',
    7: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 0, 10]]) == 5.5',
    8: 'assert candidate(squares=[[0, 0, 3], [1, 1, 2], [2, 2, 1]]) == 1.8',
    9: 'assert candidate(squares=[[0, 0, 2], [1, 1, 1]]) == 1.1666666666666667',
    10: 'assert candidate(squares=[[0, 0, 5], [1, 1, 3], [2, 2, 2], [3, 3, 1]]) == 2.65',
    11: 'assert candidate(squares=[[0, 0, 4], [2, 2, 2], [1, 1, 2]]) == 2.25',
    12: 'assert candidate(squares=[[0, 0, 3], [3, 3, 3], [1, 1, 1]]) == 2.8333333333333335',
    13: 'assert candidate(squares=[[0, 0, 1], [2, 2, 1]]) == 1.0',
    14: 'assert candidate(squares=[[0, 0, 5], [5, 5, 5], [10, 10, 5]]) == 7.5',
    15: 'assert candidate(squares=[[0, 0, 3], [1, 1, 2], [4, 4, 1]]) == 1.8',
    16: 'assert candidate(squares=[[0, 0, 2], [0, 2, 2], [2, 0, 2], [2, 2, 2], [1, 1, 2], [3, 3, 2]]) == 2.3333333333333335',
    17: 'assert candidate(squares=[[0, 0, 5], [3, 3, 5], [6, 6, 5], [9, 9, 5]]) == 7.0',
    18: 'assert candidate(squares=[[0, 0, 1000], [100, 100, 500], [200, 200, 300], [300, 300, 200], [400, 400, 100], [0, 500, 1000], [100, 600, 500], [200, 700, 300], [300, 800, 200], [400, 900, 100]]) == 717.8571428571429',
    19: 'assert candidate(squares=[[0, 0, 7], [2, 1, 5], [4, 2, 3], [6, 3, 1], [8, 4, 1], [10, 5, 1]]) == 3.5625',
    21: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 10, 3], [15, 15, 2]]) == 6.266666666666667',
    22: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 10, 1], [12, 12, 3], [15, 15, 2]]) == 6.3',
    23: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 10, 1], [15, 15, 2], [20, 20, 3]]) == 6.3',
    24: 'assert candidate(squares=[[10, 10, 10], [10, 20, 10], [10, 30, 10], [20, 10, 10], [20, 20, 10], [20, 30, 10], [30, 10, 10], [30, 20, 10], [30, 30, 10]]) == 25.0',
    25: 'assert candidate(squares=[[0, 0, 3], [3, 3, 3], [6, 6, 3], [9, 9, 3], [12, 12, 3], [15, 15, 3], [18, 18, 3], [21, 21, 3], [24, 24, 3]]) == 13.5',
    26: 'assert candidate(squares=[[0, 0, 100], [50, 50, 100], [100, 0, 100], [150, 50, 100]]) == 75.0',
    27: 'assert candidate(squares=[[0, 0, 1], [0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1], [0, 9, 1]]) == 5.0',
    28: 'assert candidate(squares=[[1, 1, 2], [1, 3, 2], [1, 5, 2], [1, 7, 2], [1, 9, 2], [1, 11, 2], [1, 13, 2], [1, 15, 2], [1, 17, 2], [1, 19, 2]]) == 11.0',
    29: 'assert candidate(squares=[[0, 0, 1], [0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1], [0, 9, 1], [0, 10, 1]]) == 5.5',
    30: 'assert candidate(squares=[[0, 0, 7], [7, 7, 7], [3, 3, 3], [5, 5, 5], [1, 1, 1], [9, 9, 1]]) == 6.833333333333333',
    31: 'assert candidate(squares=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1], [10, 10, 1]]) == 5.5',
    32: 'assert candidate(squares=[[0, 0, 5], [3, 2, 3], [1, 4, 2], [6, 1, 4]]) == 3.083333333333333',
    33: 'assert candidate(squares=[[0, 0, 100], [20, 0, 90], [40, 0, 80], [60, 0, 70], [80, 0, 60], [100, 0, 50], [120, 0, 40], [140, 0, 30], [160, 0, 20], [180, 0, 10]]) == 36.42857142857143',
    35: 'assert candidate(squares=[[1, 1, 3], [4, 4, 3], [7, 7, 3], [10, 10, 3], [13, 13, 3], [16, 16, 3]]) == 10.0',
    36: 'assert candidate(squares=[[0, 0, 10], [10, 0, 10], [5, 5, 5], [15, 5, 5], [20, 0, 10], [25, 0, 10]]) == 5.5',
    38: 'assert candidate(squares=[[10, 10, 10], [15, 15, 10], [20, 20, 10], [25, 25, 10], [30, 30, 10], [35, 35, 10], [40, 40, 10], [45, 45, 10], [50, 50, 10]]) == 35.0',
    39: 'assert candidate(squares=[[0, 0, 1], [2, 0, 1], [4, 0, 1], [6, 0, 1], [8, 0, 1], [10, 0, 1], [12, 0, 1], [14, 0, 1], [16, 0, 1], [18, 0, 1], [20, 0, 1]]) == 0.5',
    40: 'assert candidate(squares=[[10, 10, 5], [15, 15, 5], [20, 20, 5], [25, 25, 5], [30, 30, 5], [35, 35, 5], [40, 40, 5], [45, 45, 5]]) == 30.0',
    41: 'assert candidate(squares=[[0, 0, 10], [1, 0, 9], [2, 0, 8], [3, 0, 7], [4, 0, 6], [5, 0, 5], [6, 0, 4], [7, 0, 3], [8, 0, 2], [9, 0, 1]]) == 3.642857142857143',
    43: 'assert candidate(squares=[[0, 0, 50], [10, 10, 40], [20, 20, 30], [30, 30, 20], [40, 40, 10], [50, 50, 5]]) == 31.160714285714285',
    44: 'assert candidate(squares=[[0, 0, 1], [1, 0, 1], [2, 0, 1], [3, 0, 1], [4, 0, 1], [5, 0, 1], [6, 0, 1], [7, 0, 1], [8, 0, 1], [9, 0, 1], [10, 0, 1], [11, 0, 1], [12, 0, 1], [13, 0, 1], [14, 0, 1], [15, 0, 1], [16, 0, 1], [17, 0, 1], [18, 0, 1], [19, 0, 1]]) == 0.5',
    46: 'assert candidate(squares=[[0, 0, 10], [5, 5, 10], [10, 0, 10], [5, 10, 10]]) == 8.333333333333334',
    47: 'assert candidate(squares=[[0, 0, 5], [1, 1, 3], [2, 2, 4], [3, 3, 2], [4, 4, 1]]) == 3.1785714285714284',
    48: 'assert candidate(squares=[[0, 0, 10], [0, 10, 10], [0, 20, 10], [10, 0, 10], [10, 10, 10], [10, 20, 10], [20, 0, 10], [20, 10, 10], [20, 20, 10]]) == 15.0',
    49: 'assert candidate(squares=[[0, 0, 10], [1, 1, 9], [2, 2, 8], [3, 3, 7], [4, 4, 6], [5, 5, 5], [6, 6, 4], [7, 7, 3], [8, 8, 2], [9, 9, 1]]) == 6.357142857142857',
    50: 'assert candidate(squares=[[2, 0, 6], [8, 0, 4], [5, 5, 3], [1, 1, 5]]) == 3.2',
    52: 'assert candidate(squares=[[1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1]]) == 4.0',
    53: 'assert candidate(squares=[[0, 0, 2], [1, 1, 2], [2, 2, 2], [3, 3, 2], [4, 4, 2], [5, 5, 2], [6, 6, 2], [7, 7, 2], [8, 8, 2], [9, 9, 2], [10, 10, 2], [11, 11, 2], [12, 12, 2], [13, 13, 2], [14, 14, 2]]) == 8.0',
    54: 'assert candidate(squares=[[1, 1, 3], [4, 4, 3], [7, 7, 3], [10, 10, 3], [2, 2, 2], [5, 5, 2], [8, 8, 2], [11, 11, 2]]) == 7.0',
    55: 'assert candidate(squares=[[0, 0, 10], [2, 1, 10], [4, 2, 10], [6, 3, 10], [8, 4, 10], [10, 5, 10]]) == 7.5',
    56: 'assert candidate(squares=[[0, 0, 100], [20, 20, 50], [40, 40, 30], [60, 60, 20], [80, 80, 10], [10, 10, 80], [30, 30, 60], [50, 50, 40], [70, 70, 20]]) == 54.861111111111114',
    58: 'assert candidate(squares=[[1, 1, 3], [2, 2, 3], [1, 4, 3], [3, 5, 3]]) == 4.5',
    59: 'assert candidate(squares=[[0, 0, 5], [5, 0, 5], [10, 0, 5], [15, 0, 5], [20, 0, 5], [25, 0, 5], [30, 0, 5], [35, 0, 5], [40, 0, 5]]) == 2.5',
    61: 'assert candidate(squares=[[0, 0, 10], [5, 0, 10], [10, 0, 10], [15, 0, 10], [20, 0, 10], [25, 0, 10], [30, 0, 10], [35, 0, 10], [40, 0, 10], [45, 0, 10]]) == 5.0',
    62: 'assert candidate(squares=[[0, 0, 1000], [100, 100, 500], [200, 200, 300], [300, 300, 200], [400, 400, 100], [500, 500, 50], [600, 600, 25], [700, 700, 10], [800, 800, 5], [900, 900, 1]]) == 431.7264285714286',
    63: 'assert candidate(squares=[[0, 0, 1], [1, 0, 1], [2, 0, 1], [3, 0, 1], [4, 0, 1], [5, 0, 1], [6, 0, 1], [7, 0, 1], [8, 0, 1], [9, 0, 1], [10, 0, 1], [11, 0, 1], [12, 0, 1], [13, 0, 1], [14, 0, 1], [15, 0, 1], [16, 0, 1], [17, 0, 1], [18, 0, 1], [19, 0, 1], [20, 0, 1]]) == 0.5',
    64: 'assert candidate(squares=[[0, 0, 10], [0, 10, 10], [0, 20, 10], [0, 30, 10], [0, 40, 10], [0, 50, 10], [0, 60, 10], [0, 70, 10], [0, 80, 10], [0, 90, 10], [0, 100, 10], [0, 110, 10], [0, 120, 10], [0, 130, 10], [0, 140, 10], [0, 150, 10]]) == 80.0',
    65: 'assert candidate(squares=[[0, 0, 5], [1, 1, 4], [2, 2, 3], [3, 3, 2], [4, 4, 1]]) == 3.107142857142857',
    67: 'assert candidate(squares=[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15]]) == 17.166666666666668',
    68: 'assert candidate(squares=[[1, 1, 5], [2, 2, 5], [3, 3, 5], [4, 4, 5], [5, 5, 5]]) == 5.5',
    69: 'assert candidate(squares=[[0, 0, 6], [1, 3, 4], [3, 0, 4], [5, 1, 4]]) == 3.2222222222222223',
    70: 'assert candidate(squares=[[0, 0, 100], [10, 10, 50], [20, 20, 30], [30, 30, 20], [40, 40, 10], [0, 50, 100], [10, 60, 50], [20, 70, 30], [30, 80, 20], [40, 90, 10]]) == 71.78571428571429',
    71: 'assert candidate(squares=[[0, 0, 10], [5, 5, 10], [10, 10, 10], [15, 15, 10]]) == 12.5',
    72: 'assert candidate(squares=[[0, 0, 10], [2, 0, 5], [5, 5, 3], [7, 7, 2], [8, 8, 1]]) == 4.633333333333334',
    73: 'assert candidate(squares=[[10, 10, 5], [15, 15, 4], [20, 20, 3], [25, 25, 2], [30, 30, 1]]) == 15.625',
    74: 'assert candidate(squares=[[0, 0, 1], [1, 0, 1], [2, 0, 1], [3, 0, 1], [4, 0, 1], [5, 0, 1], [6, 0, 1], [7, 0, 1], [8, 0, 1], [9, 0, 1], [0, 1, 1], [1, 1, 1], [2, 1, 1], [3, 1, 1], [4, 1, 1], [5, 1, 1], [6, 1, 1], [7, 1, 1], [8, 1, 1], [9, 1, 1]]) == 1.0',
    76: 'assert candidate(squares=[[0, 0, 5], [1, 1, 5], [2, 2, 5], [3, 3, 5], [4, 4, 5], [0, 5, 5], [1, 6, 5], [2, 7, 5], [3, 8, 5], [4, 9, 5]]) == 7.0',
    77: 'assert candidate(squares=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1], [7, 7, 1], [8, 8, 1], [9, 9, 1]]) == 5.0',
    78: 'assert candidate(squares=[[0, 0, 10], [5, 5, 10], [10, 10, 10], [15, 15, 10], [20, 20, 10]]) == 15.0',
    79: 'assert candidate(squares=[[0, 0, 5], [5, 5, 5], [10, 10, 5], [15, 15, 5]]) == 10.0',
    80: 'assert candidate(squares=[[0, 0, 8], [1, 1, 7], [2, 2, 6], [3, 3, 5], [4, 4, 4], [5, 5, 3], [6, 6, 2], [7, 7, 1]]) == 5.0606060606060606',
    81: 'assert candidate(squares=[[0, 0, 7], [3, 3, 5], [6, 6, 3], [9, 9, 1], [1, 1, 6], [4, 4, 4], [7, 7, 2]]) == 4.863636363636363',
    83: 'assert candidate(squares=[[0, 0, 1], [1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1]]) == 3.0',
    84: 'assert candidate(squares=[[0, 0, 1], [1, 0, 1], [2, 0, 1], [3, 0, 1], [4, 0, 1], [5, 0, 1], [6, 0, 1], [7, 0, 1], [8, 0, 1], [9, 0, 1]]) == 0.5',
    85: 'assert candidate(squares=[[0, 0, 10], [1, 2, 10], [2, 4, 10], [3, 6, 10], [4, 8, 10], [5, 1, 10], [6, 3, 10], [7, 5, 10], [8, 7, 10], [9, 9, 10]]) == 9.5',
    86: 'assert candidate(squares=[[0, 0, 1], [1, 2, 1], [2, 4, 1], [3, 6, 1], [4, 8, 1], [5, 10, 1], [6, 12, 1]]) == 6.5',
    87: 'assert candidate(squares=[[1, 1, 4], [1, 5, 4], [5, 1, 4], [5, 5, 4]]) == 5.0',
    88: 'assert candidate(squares=[[0, 0, 100], [20, 0, 80], [40, 0, 60], [60, 0, 40], [80, 0, 20]]) == 37.85714285714286',
    89: 'assert candidate(squares=[[0, 0, 10], [1, 2, 3], [4, 6, 2], [7, 8, 4]]) == 5.55',
    90: 'assert candidate(squares=[[1, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [1, 5, 1], [1, 6, 1], [1, 7, 1], [1, 8, 1], [1, 9, 1]]) == 5.5',
    91: 'assert candidate(squares=[[0, 0, 20], [5, 5, 20], [10, 10, 20], [15, 15, 20], [20, 20, 20], [0, 20, 20], [5, 25, 20], [10, 30, 20], [15, 35, 20], [20, 40, 20]]) == 30.0',
    92: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 10, 2], [15, 15, 1]]) == 6.0',
    93: 'assert candidate(squares=[[0, 0, 8], [4, 4, 4], [8, 0, 8], [12, 4, 4], [16, 0, 8], [20, 4, 4]]) == 4.666666666666667',
    94: 'assert candidate(squares=[[0, 0, 1], [1, 1, 2], [2, 2, 3], [3, 3, 4], [4, 4, 5]]) == 5.055555555555555',
    95: 'assert candidate(squares=[[1, 1, 2], [3, 3, 2], [5, 5, 2], [7, 7, 2], [9, 9, 2]]) == 6.0',
    97: 'assert candidate(squares=[[0, 0, 1], [0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1], [0, 9, 1], [0, 10, 1], [0, 11, 1], [0, 12, 1], [0, 13, 1], [0, 14, 1], [0, 15, 1], [0, 16, 1], [0, 17, 1], [0, 18, 1], [0, 19, 1]]) == 10.0',
    98: 'assert candidate(squares=[[0, 0, 1], [0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]]) == 2.5',
    99: 'assert candidate(squares=[[0, 0, 10], [5, 5, 5], [10, 10, 2]]) == 5.966666666666667',
    100: 'assert candidate(squares=[[0, 0, 5], [5, 0, 5], [10, 0, 5], [15, 0, 5]]) == 2.5',
    101: 'assert candidate(squares=[[0, 0, 5], [3, 0, 5], [6, 0, 5], [9, 0, 5]]) == 2.5',
    102: 'assert candidate(squares=[[0, 0, 10], [0, 10, 10], [0, 20, 10], [0, 30, 10], [0, 40, 10], [0, 50, 10], [0, 60, 10], [0, 70, 10], [0, 80, 10], [0, 90, 10]]) == 50.0',
    103: 'assert candidate(squares=[[1, 1, 10], [2, 2, 10], [3, 3, 10], [4, 4, 10], [5, 5, 10], [6, 6, 10], [7, 7, 10], [8, 8, 10], [9, 9, 10]]) == 10.0',
    104: 'assert candidate(squares=[[0, 0, 2], [1, 0, 2], [2, 0, 2], [3, 0, 2], [4, 0, 2], [5, 0, 2], [6, 0, 2], [7, 0, 2], [8, 0, 2], [9, 0, 2]]) == 1.0',
    105: 'assert candidate(squares=[[1, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1], [1, 5, 1]]) == 3.5',
    106: 'assert candidate(squares=[[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4], [5, 5, 5], [6, 6, 6], [7, 7, 7], [8, 8, 8], [9, 9, 9]]) == 10.583333333333334',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
