"""
Validation for LeetCode problem: button-with-longest-push-time (question 3386, Easy)

Usage:
    python3 button-with-longest-push-time.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().buttonWithLongestTime'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 103 of the CSV's 104 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [57]
TESTS = {
    0: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]) == 1',
    1: 'assert candidate(events=[[3, 1], [1, 3], [2, 6], [3, 10]]) == 3',
    2: 'assert candidate(events=[[10, 5], [1, 7]]) == 10',
    3: 'assert candidate(events=[[100, 100], [200, 200], [100, 300], [200, 400]]) == 100',
    4: 'assert candidate(events=[[3, 1], [3, 4], [5, 8], [5, 12], [3, 16]]) == 3',
    5: 'assert candidate(events=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50]]) == 1',
    6: 'assert candidate(events=[[5, 10], [5, 15], [5, 20], [5, 25]]) == 5',
    7: 'assert candidate(events=[[5, 10], [3, 12], [5, 18], [1, 25]]) == 5',
    8: 'assert candidate(events=[[2, 3], [4, 8], [2, 15], [3, 20]]) == 2',
    9: 'assert candidate(events=[[5, 10], [3, 15], [5, 25], [2, 30]]) == 5',
    10: 'assert candidate(events=[[3, 3], [4, 8], [2, 15], [4, 20]]) == 2',
    11: 'assert candidate(events=[[5, 10], [5, 20], [5, 30], [5, 40]]) == 5',
    12: 'assert candidate(events=[[5, 1], [5, 2], [5, 3], [5, 4], [5, 5]]) == 5',
    13: 'assert candidate(events=[[1, 2], [2, 5], [3, 9], [1, 15]]) == 1',
    14: 'assert candidate(events=[[5, 1], [5, 2], [5, 4], [5, 8], [5, 16], [5, 32], [5, 64], [5, 128], [5, 256]]) == 5',
    15: 'assert candidate(events=[[7, 1], [8, 5], [9, 10], [7, 20], [8, 30], [9, 40], [7, 50]]) == 7',
    16: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [2, 6], [2, 7], [2, 8], [2, 9], [2, 10], [2, 11], [2, 12]]) == 1',
    17: 'assert candidate(events=[[9, 1], [4, 6], [9, 10], [3, 15], [9, 20], [2, 25], [3, 30]]) == 2',
    18: 'assert candidate(events=[[5, 5], [3, 10], [7, 15], [2, 20], [5, 25], [3, 30], [7, 35]]) == 2',
    19: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [1, 20]]) == 1',
    20: 'assert candidate(events=[[1, 2], [2, 3], [3, 5], [4, 10], [5, 15], [6, 20], [7, 25], [8, 30], [9, 35], [10, 40], [1, 45]]) == 1',
    21: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10]]) == 1',
    22: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [1, 15], [2, 20], [3, 25], [4, 30], [5, 35]]) == 1',
    23: 'assert candidate(events=[[1, 2], [2, 5], [3, 9], [4, 14], [5, 20], [1, 26], [2, 32], [3, 38], [4, 44], [5, 50]]) == 1',
    24: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [1, 11], [2, 12], [3, 13], [4, 14], [5, 15]]) == 1',
    25: 'assert candidate(events=[[1, 1], [2, 3], [3, 6], [4, 10], [5, 15], [6, 21], [7, 28], [8, 36], [9, 45]]) == 9',
    26: 'assert candidate(events=[[7, 10], [5, 15], [3, 20], [8, 25], [5, 30], [7, 35]]) == 7',
    27: 'assert candidate(events=[[2, 1], [3, 4], [1, 8], [2, 15], [3, 20]]) == 2',
    28: 'assert candidate(events=[[1, 1], [1, 100], [2, 101], [2, 200], [3, 201], [3, 300], [4, 301], [4, 400]]) == 1',
    29: 'assert candidate(events=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50], [6, 60], [7, 70], [8, 80], [9, 90], [10, 100], [1, 110]]) == 1',
    30: 'assert candidate(events=[[1, 100], [2, 110], [3, 130], [1, 150], [2, 170], [3, 200], [1, 220]]) == 1',
    31: 'assert candidate(events=[[1, 100], [2, 200], [3, 300], [4, 400], [5, 500], [6, 600], [7, 700], [8, 800], [9, 900], [10, 1000]]) == 1',
    32: 'assert candidate(events=[[7, 5], [3, 10], [7, 18], [5, 23], [3, 29], [7, 37], [5, 45], [3, 50]]) == 5',
    33: 'assert candidate(events=[[1, 1], [2, 10], [3, 20], [4, 30], [5, 40], [6, 50], [7, 60], [8, 70], [9, 80], [10, 90]]) == 3',
    34: 'assert candidate(events=[[1, 1], [2, 10], [3, 20], [4, 30], [5, 40], [1, 50], [2, 60], [3, 70], [4, 80], [5, 90], [1, 100], [2, 110], [3, 120], [4, 130], [5, 140]]) == 1',
    35: 'assert candidate(events=[[1, 1], [2, 3], [3, 6], [4, 10], [5, 15], [6, 21], [7, 28], [8, 36], [9, 45], [10, 55]]) == 10',
    36: 'assert candidate(events=[[100, 100], [200, 150], [100, 200], [300, 250], [200, 300], [100, 350]]) == 100',
    37: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [1, 5], [2, 7], [3, 9], [1, 11], [2, 13], [3, 15]]) == 1',
    38: 'assert candidate(events=[[1, 2], [2, 4], [3, 8], [4, 16], [5, 32], [6, 64], [7, 128], [8, 256], [9, 512], [10, 1024]]) == 10',
    39: 'assert candidate(events=[[10, 10], [20, 20], [30, 30], [10, 40], [20, 50], [30, 60], [10, 70], [20, 80], [30, 90], [10, 100], [20, 110], [30, 120]]) == 10',
    40: 'assert candidate(events=[[100, 100], [200, 200], [300, 300], [100, 400], [200, 500], [300, 600], [100, 700], [200, 800], [300, 900]]) == 100',
    41: 'assert candidate(events=[[8, 5], [3, 10], [8, 15], [3, 20], [8, 25], [3, 30], [8, 35], [3, 40], [8, 45], [3, 50]]) == 3',
    42: 'assert candidate(events=[[1, 1000], [2, 1010], [3, 1030], [4, 1060], [5, 1100], [6, 1150], [7, 1210], [8, 1280], [9, 1360], [10, 1450]]) == 1',
    43: 'assert candidate(events=[[100, 100], [200, 200], [300, 300], [400, 400], [100, 500], [200, 600], [300, 700], [400, 800]]) == 100',
    44: 'assert candidate(events=[[1, 10], [2, 25], [3, 35], [4, 50], [5, 70], [6, 90], [7, 110], [8, 130], [9, 150], [10, 170]]) == 5',
    45: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [2, 6], [2, 7], [2, 8], [2, 9], [2, 10]]) == 1',
    46: 'assert candidate(events=[[1, 1], [2, 3], [1, 6], [3, 10], [1, 15], [2, 20], [3, 25], [1, 30], [2, 35], [3, 40], [1, 45], [2, 50], [3, 55]]) == 1',
    47: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10]]) == 1',
    48: 'assert candidate(events=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50], [1, 60], [2, 70], [3, 80], [4, 90], [5, 100], [1, 110], [2, 120], [3, 130]]) == 1',
    49: 'assert candidate(events=[[5, 2], [5, 4], [5, 6], [5, 8], [5, 10], [5, 12], [5, 14], [5, 16], [5, 18], [5, 20], [5, 22]]) == 5',
    50: 'assert candidate(events=[[7, 10], [8, 15], [9, 20], [10, 30], [7, 40], [8, 50], [9, 60]]) == 7',
    51: 'assert candidate(events=[[1, 1], [2, 3], [3, 6], [1, 10], [2, 15], [3, 21], [1, 30], [2, 35]]) == 1',
    52: 'assert candidate(events=[[1, 1], [2, 10], [3, 20], [1, 30], [2, 40], [3, 50], [1, 60], [2, 70], [3, 80], [1, 90], [2, 100], [3, 110], [1, 120]]) == 1',
    53: 'assert candidate(events=[[1, 10], [2, 20], [3, 30], [4, 40], [1, 50], [2, 60], [3, 70], [4, 80], [1, 90], [2, 100], [3, 110], [4, 120]]) == 1',
    54: 'assert candidate(events=[[1, 1], [2, 3], [3, 6], [1, 10], [2, 15], [3, 21]]) == 3',
    55: 'assert candidate(events=[[9, 1], [9, 2], [9, 3], [9, 4], [9, 5], [9, 6], [9, 7], [9, 8], [9, 9], [9, 10]]) == 9',
    56: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [1, 20]]) == 1',
    58: 'assert candidate(events=[[100, 100], [200, 200], [100, 300], [200, 400], [100, 500], [200, 600]]) == 100',
    59: 'assert candidate(events=[[2, 3], [7, 8], [5, 12], [2, 18], [7, 22], [1, 30]]) == 1',
    60: 'assert candidate(events=[[1, 1], [1, 2], [2, 3], [2, 4], [3, 5], [3, 6], [4, 7], [4, 8], [5, 9], [5, 10], [6, 11], [6, 12], [7, 13], [7, 14], [8, 15], [8, 16], [9, 17], [9, 18], [10, 19], [10, 20]]) == 1',
    61: 'assert candidate(events=[[1, 1], [2, 3], [3, 6], [4, 10], [5, 15], [1, 20]]) == 1',
    62: 'assert candidate(events=[[1, 1], [2, 10], [3, 20], [4, 30], [5, 40], [6, 50], [7, 60], [8, 70], [9, 80], [10, 90], [1, 100], [2, 110], [3, 120], [4, 130], [5, 140], [6, 150], [7, 160], [8, 170], [9, 180], [10, 190]]) == 1',
    63: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [1, 20], [2, 30], [3, 40], [4, 50], [5, 60], [6, 70], [7, 80], [8, 90], [9, 100], [10, 110]]) == 1',
    64: 'assert candidate(events=[[1, 1], [1, 2], [1, 4], [1, 8], [1, 16], [1, 32], [1, 64], [1, 128], [1, 256], [1, 512]]) == 1',
    65: 'assert candidate(events=[[1, 1], [2, 3], [3, 7], [4, 15], [5, 25], [6, 40]]) == 6',
    66: 'assert candidate(events=[[5, 5], [5, 15], [5, 25], [5, 35], [5, 45], [5, 55], [5, 65], [5, 75], [5, 85], [5, 95], [5, 105]]) == 5',
    67: 'assert candidate(events=[[1, 100], [2, 150], [3, 200], [1, 250], [2, 300], [3, 350], [1, 400], [2, 450], [3, 500], [1, 550], [2, 600], [3, 650], [1, 700]]) == 1',
    68: 'assert candidate(events=[[9, 10], [8, 20], [7, 30], [6, 40], [5, 50], [4, 60], [3, 70], [2, 80], [1, 90]]) == 1',
    69: 'assert candidate(events=[[1, 2], [2, 4], [3, 6], [4, 8], [5, 10], [1, 12], [2, 14], [3, 16], [4, 18], [5, 20]]) == 1',
    70: 'assert candidate(events=[[1, 1], [2, 1000], [3, 2000], [4, 3000], [5, 4000], [6, 5000], [7, 6000], [8, 7000], [9, 8000], [10, 9000]]) == 3',
    71: 'assert candidate(events=[[5, 5], [4, 10], [3, 15], [2, 20], [1, 25], [5, 30], [4, 35], [3, 40], [2, 45], [1, 50]]) == 1',
    72: 'assert candidate(events=[[7, 3], [1, 5], [2, 10], [7, 15], [3, 20], [1, 25], [2, 30], [7, 35], [1, 40]]) == 1',
    73: 'assert candidate(events=[[10, 10], [9, 20], [8, 30], [7, 40], [6, 50], [5, 60], [4, 70], [3, 80], [2, 90], [1, 100], [1, 110]]) == 1',
    74: 'assert candidate(events=[[10, 1], [20, 5], [30, 10], [40, 20], [50, 30], [60, 40], [70, 50], [80, 60], [90, 70], [100, 80], [110, 90], [120, 100]]) == 40',
    75: 'assert candidate(events=[[5, 1], [5, 2], [5, 3], [5, 4], [5, 5], [5, 6], [5, 7], [5, 8], [5, 9], [5, 10], [5, 11], [5, 12], [5, 13], [5, 14], [5, 15]]) == 5',
    76: 'assert candidate(events=[[5, 10], [3, 15], [7, 20], [1, 25], [2, 30], [8, 35], [6, 40], [9, 45], [4, 50]]) == 5',
    77: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10], [2, 11]]) == 1',
    78: 'assert candidate(events=[[10, 10], [20, 20], [30, 30], [40, 40], [50, 50], [10, 60], [20, 70], [30, 80], [40, 90], [50, 100], [10, 110], [20, 120], [30, 130], [40, 140], [50, 150]]) == 10',
    79: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [2, 6], [2, 7], [2, 8], [2, 9], [2, 10]]) == 1',
    80: 'assert candidate(events=[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6], [7, 7], [8, 8], [9, 9], [10, 10], [1, 11], [2, 12], [3, 13], [4, 14], [5, 15], [6, 16], [7, 17], [8, 18], [9, 19], [10, 20]]) == 1',
    81: 'assert candidate(events=[[5, 1], [5, 2], [5, 3], [5, 4], [5, 5], [5, 6], [5, 7], [5, 8], [5, 9], [5, 10], [1, 11]]) == 1',
    82: 'assert candidate(events=[[5, 1], [10, 2], [15, 4], [20, 8], [25, 16], [30, 32], [35, 64], [40, 128], [45, 256], [50, 512]]) == 50',
    83: 'assert candidate(events=[[5, 1], [10, 5], [15, 10], [20, 20], [25, 30], [30, 40], [35, 55], [40, 70], [45, 85], [50, 100]]) == 35',
    84: 'assert candidate(events=[[5, 5], [15, 15], [25, 25], [35, 35], [45, 45], [55, 55], [65, 65], [75, 75], [85, 85], [95, 95]]) == 15',
    85: 'assert candidate(events=[[1, 1], [2, 4], [3, 9], [4, 16], [5, 25], [6, 36], [7, 49], [8, 64], [9, 81], [10, 100], [11, 121], [12, 144]]) == 12',
    86: 'assert candidate(events=[[100, 10], [200, 20], [100, 30], [300, 40], [100, 50], [200, 60], [300, 70], [400, 80]]) == 100',
    87: 'assert candidate(events=[[9, 9], [8, 18], [7, 27], [6, 36], [5, 45], [4, 54], [3, 63], [2, 72], [1, 81], [1, 90]]) == 1',
    88: 'assert candidate(events=[[1, 10], [2, 15], [3, 20], [1, 25], [2, 30], [3, 35], [1, 40], [2, 45]]) == 1',
    89: 'assert candidate(events=[[10, 10], [20, 15], [30, 25], [40, 40], [50, 65], [60, 100], [70, 150], [80, 225], [90, 325], [100, 450]]) == 100',
    90: 'assert candidate(events=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50], [1, 60], [2, 70], [3, 80], [4, 90], [5, 100]]) == 1',
    91: 'assert candidate(events=[[5, 2], [5, 4], [5, 8], [5, 16], [5, 32], [5, 64], [5, 128]]) == 5',
    92: 'assert candidate(events=[[2, 3], [4, 8], [1, 15], [4, 20], [3, 26], [2, 35]]) == 2',
    93: 'assert candidate(events=[[5, 10], [3, 15], [5, 20], [1, 25], [3, 30], [5, 35], [1, 40], [3, 45], [5, 50], [1, 55], [3, 60], [5, 65], [1, 70], [3, 75]]) == 5',
    94: 'assert candidate(events=[[10, 10], [20, 20], [30, 30], [40, 40], [50, 50], [60, 60], [70, 70], [80, 80], [90, 90], [100, 100], [10, 110]]) == 10',
    95: 'assert candidate(events=[[1, 1], [1, 2], [1, 3], [1, 4], [1, 5], [1, 6], [1, 7], [1, 8], [1, 9], [1, 10], [2, 11], [2, 20], [2, 30], [2, 40], [2, 50]]) == 2',
    96: 'assert candidate(events=[[2, 3], [4, 8], [1, 15], [2, 22], [4, 30], [3, 35]]) == 4',
    97: 'assert candidate(events=[[1, 1], [2, 3], [1, 6], [2, 10], [3, 15], [1, 20]]) == 1',
    98: 'assert candidate(events=[[1, 2], [1, 5], [1, 10], [1, 15], [1, 20], [1, 25], [1, 30], [1, 35], [1, 40], [1, 45], [1, 50]]) == 1',
    99: 'assert candidate(events=[[5, 5], [5, 10], [1, 15], [1, 20], [2, 25], [2, 30], [3, 35], [3, 40], [4, 45], [4, 50]]) == 1',
    100: 'assert candidate(events=[[1, 100], [2, 200], [3, 300], [4, 400], [5, 500], [6, 600], [7, 700], [8, 800], [9, 900], [10, 1000], [11, 1100], [12, 1200], [13, 1300], [14, 1400]]) == 1',
    101: 'assert candidate(events=[[7, 5], [8, 10], [9, 15], [7, 20], [8, 25], [9, 30], [7, 35]]) == 7',
    102: 'assert candidate(events=[[10, 1], [20, 3], [30, 6], [40, 10], [50, 15], [60, 21], [70, 28], [80, 36], [90, 45]]) == 90',
    103: 'assert candidate(events=[[5, 1], [5, 2], [5, 4], [5, 8], [5, 16], [5, 32], [5, 64], [5, 128], [5, 256], [5, 512], [5, 1024]]) == 5',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
