"""
Validation for LeetCode problem: maximum-sum-with-at-most-k-elements (question 3462, Medium)

Usage:
    python3 maximum-sum-with-at-most-k-elements.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxSum'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 84 of the CSV's 90 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [7, 19, 67, 68, 87, 89]
TESTS = {
    0: 'assert candidate(grid=[[10, 20, 30], [5, 15, 25], [1, 9, 18]], limits=[2, 1, 2], k=5) == 102',
    1: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6]], limits=[2, 2], k=3) == 21',
    2: 'assert candidate(grid=[[1, 2], [3, 4]], limits=[1, 2], k=2) == 7',
    3: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0]], limits=[1, 2], k=1) == 0',
    4: 'assert candidate(grid=[[1, 2, 3], [4, 5, 6], [7, 8, 9]], limits=[3, 3, 3], k=6) == 39',
    5: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]], limits=[5, 5, 5], k=12) == 27',
    6: 'assert candidate(grid=[[1000, 900, 800, 700, 600], [500, 400, 300, 200, 100]], limits=[3, 4], k=6) == 3900',
    8: 'assert candidate(grid=[[0, 0, 0, 0], [1, 1, 1, 1], [2, 2, 2, 2], [3, 3, 3, 3]], limits=[0, 2, 2, 2], k=5) == 11',
    9: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3]], limits=[1, 2, 3], k=6) == 14',
    10: 'assert candidate(grid=[[100, 200], [300, 400], [500, 600]], limits=[1, 1, 1], k=3) == 1200',
    11: 'assert candidate(grid=[[100000, 90000, 80000, 70000], [60000, 50000, 40000, 30000]], limits=[4, 4], k=3) == 270000',
    12: 'assert candidate(grid=[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]], limits=[10, 10, 10], k=15) == 15',
    13: 'assert candidate(grid=[[5, 3, 7, 9, 11], [8, 2, 6, 4, 10], [12, 14, 16, 18, 20]], limits=[3, 2, 5], k=8) == 110',
    14: 'assert candidate(grid=[[9, 8, 7, 6], [5, 4, 3, 2], [1, 0, 9, 8]], limits=[2, 3, 4], k=6) == 43',
    15: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0], [0, 0, 0]], limits=[1, 1, 1], k=1) == 0',
    16: 'assert candidate(grid=[[5, 2, 9, 1], [8, 4, 6, 7], [3, 10, 12, 11]], limits=[3, 2, 3], k=6) == 57',
    17: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0], [0, 0, 0]], limits=[1, 1, 1], k=3) == 0',
    18: 'assert candidate(grid=[[10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150]], limits=[2, 3, 2], k=7) == 650',
    20: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6], [1, 9, 18], [21, 2, 10], [3, 15, 12]], limits=[2, 2, 2, 2, 2], k=10) == 111',
    21: 'assert candidate(grid=[[9, 8, 7, 6], [5, 4, 3, 2], [1, 0, 0, 0]], limits=[3, 3, 2], k=5) == 33',
    22: 'assert candidate(grid=[[100, 200], [300, 400], [500, 600], [700, 800]], limits=[1, 2, 2, 1], k=5) == 2600',
    23: 'assert candidate(grid=[[10, 20, 30], [30, 20, 10], [10, 20, 30]], limits=[1, 1, 1], k=2) == 60',
    24: 'assert candidate(grid=[[10, 20, 30, 40], [5, 15, 25, 35], [1, 9, 18, 27]], limits=[4, 3, 3], k=7) == 195',
    25: 'assert candidate(grid=[[50, 40, 30], [20, 10, 0], [60, 70, 80], [90, 100, 110]], limits=[2, 2, 2, 2], k=7) == 470',
    26: 'assert candidate(grid=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]], limits=[5, 3, 1], k=8) == 56',
    27: 'assert candidate(grid=[[10000, 20000], [30000, 40000], [50000, 60000]], limits=[1, 1, 1], k=2) == 100000',
    28: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], limits=[5, 5, 5], k=15) == 15',
    29: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6], [1, 9, 18], [10, 15, 20]], limits=[1, 2, 1, 2], k=5) == 68',
    30: 'assert candidate(grid=[[10, 20, 30, 40, 50], [5, 15, 25, 35, 45], [1, 11, 21, 31, 41]], limits=[4, 3, 2], k=7) == 272',
    31: 'assert candidate(grid=[[90, 5, 10, 70], [20, 60, 40, 30], [80, 10, 50, 45]], limits=[3, 3, 3], k=5) == 350',
    32: 'assert candidate(grid=[[100000, 100000, 100000], [90000, 90000, 90000], [80000, 80000, 80000]], limits=[3, 3, 3], k=5) == 480000',
    33: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], limits=[2, 2, 2], k=5) == 5',
    34: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], limits=[3, 3, 3], k=8) == 8',
    35: 'assert candidate(grid=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]], limits=[1, 3, 2], k=6) == 61',
    36: 'assert candidate(grid=[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]], limits=[5, 5], k=8) == 117',
    37: 'assert candidate(grid=[[9, 8, 7], [6, 5, 4], [3, 2, 1]], limits=[2, 2, 2], k=4) == 28',
    38: 'assert candidate(grid=[[5, 5, 5, 5, 5], [5, 5, 5, 5, 5], [5, 5, 5, 5, 5]], limits=[2, 2, 2], k=5) == 25',
    39: 'assert candidate(grid=[[1000, 2000, 3000], [4000, 5000, 6000], [7000, 8000, 9000]], limits=[2, 2, 2], k=4) == 28000',
    40: 'assert candidate(grid=[[9, 3, 5, 7], [1, 8, 6, 4], [2, 10, 12, 11]], limits=[3, 2, 3], k=5) == 50',
    41: 'assert candidate(grid=[[1, 3, 5, 7], [9, 11, 13, 15], [17, 19, 21, 23]], limits=[3, 2, 4], k=7) == 115',
    42: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6], [1, 9, 18], [12, 15, 17]], limits=[1, 2, 3, 3], k=7) == 86',
    43: 'assert candidate(grid=[[1, 3, 5, 7, 9], [2, 4, 6, 8, 10], [0, 1, 2, 3, 4]], limits=[3, 3, 3], k=7) == 49',
    44: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3]], limits=[3, 3, 3], k=5) == 13',
    45: 'assert candidate(grid=[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], limits=[2, 2, 2], k=5) == 0',
    46: 'assert candidate(grid=[[50, 40, 30, 20, 10], [10, 20, 30, 40, 50], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], limits=[2, 3, 3, 2], k=8) == 224',
    47: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3]], limits=[5, 5, 5], k=15) == 30',
    48: 'assert candidate(grid=[[9, 5, 3, 10], [8, 1, 12, 4], [7, 6, 2, 11]], limits=[3, 2, 3], k=7) == 63',
    49: 'assert candidate(grid=[[10000, 20000, 30000], [15000, 25000, 35000], [5000, 10000, 15000]], limits=[3, 3, 3], k=9) == 165000',
    50: 'assert candidate(grid=[[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], limits=[2, 2, 2, 2], k=8) == 36',
    51: 'assert candidate(grid=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15], [16, 17, 18, 19, 20]], limits=[1, 2, 3, 4], k=10) == 140',
    52: 'assert candidate(grid=[[15, 25, 35], [5, 10, 45], [40, 60, 70], [80, 90, 100]], limits=[1, 2, 3, 3], k=8) == 520',
    53: 'assert candidate(grid=[[5, 6, 7, 8, 9], [1, 2, 3, 4, 5], [9, 8, 7, 6, 5], [3, 4, 5, 6, 7]], limits=[3, 4, 3, 4], k=10) == 71',
    54: 'assert candidate(grid=[[50, 40, 30, 20, 10], [15, 25, 35, 45, 55], [5, 10, 15, 20, 25], [5, 10, 15, 20, 25]], limits=[5, 5, 4, 3], k=11) == 370',
    55: 'assert candidate(grid=[[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]], limits=[10], k=10) == 550',
    56: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0], [0, 0, 0]], limits=[3, 3, 3], k=5) == 0',
    57: 'assert candidate(grid=[[2, 3, 4, 5], [6, 7, 8, 9], [10, 11, 12, 13], [14, 15, 16, 17]], limits=[4, 4, 4, 4], k=16) == 152',
    58: 'assert candidate(grid=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]], limits=[1, 1, 1, 1, 1], k=5) == 30',
    59: 'assert candidate(grid=[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], limits=[4, 4, 4], k=6) == 0',
    60: 'assert candidate(grid=[[5, 3, 8], [1, 4, 7], [6, 2, 9]], limits=[1, 1, 1], k=2) == 17',
    61: 'assert candidate(grid=[[10, 20], [30, 40], [50, 60]], limits=[1, 1, 1], k=1) == 60',
    62: 'assert candidate(grid=[[100, 50, 25, 12, 6], [500, 250, 125, 62, 31], [1000, 500, 250, 125, 62], [5000, 2500, 1250, 625, 312]], limits=[4, 3, 2, 1], k=9) == 7550',
    63: 'assert candidate(grid=[[100, 200, 300], [10, 20, 30], [5, 15, 25]], limits=[2, 1, 2], k=4) == 555',
    64: 'assert candidate(grid=[[10, 20, 30, 40, 50], [25, 15, 35, 45, 55], [1, 2, 3, 4, 5], [9, 18, 27, 36, 45]], limits=[4, 4, 3, 4], k=12) == 426',
    65: 'assert candidate(grid=[[1, 2, 3, 4, 5], [10, 20, 30, 40, 50], [100, 200, 300, 400, 500]], limits=[5, 5, 5], k=10) == 1650',
    66: 'assert candidate(grid=[[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], limits=[5, 5, 5, 5], k=10) == 10',
    69: 'assert candidate(grid=[[100, 200, 300], [10, 20, 30], [5, 15, 25], [2, 4, 6]], limits=[2, 2, 2, 2], k=6) == 590',
    70: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6], [1, 9, 18], [10, 15, 20]], limits=[0, 0, 0, 0], k=0) == 0',
    71: 'assert candidate(grid=[[9, 1, 5, 7], [3, 8, 2, 6], [4, 0, 9, 1]], limits=[2, 3, 2], k=5) == 39',
    72: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0], [0, 0, 0]], limits=[1, 1, 1], k=3) == 0',
    73: 'assert candidate(grid=[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15]], limits=[1, 1, 1, 1, 1], k=5) == 45',
    74: 'assert candidate(grid=[[5, 3, 7, 9], [8, 2, 6, 4], [1, 9, 18, 27]], limits=[2, 3, 2], k=6) == 75',
    75: 'assert candidate(grid=[[5, 3, 7], [8, 2, 6], [1, 9, 18], [10, 12, 11]], limits=[2, 2, 2, 2], k=7) == 71',
    76: 'assert candidate(grid=[[1, 2, 3, 4], [4, 3, 2, 1], [5, 6, 7, 8], [8, 7, 6, 5]], limits=[2, 2, 2, 2], k=6) == 38',
    77: 'assert candidate(grid=[[100000, 90000, 80000], [70000, 60000, 50000], [40000, 30000, 20000]], limits=[2, 3, 1], k=4) == 320000',
    78: 'assert candidate(grid=[[5, 8, 12, 3, 7], [9, 4, 6, 1, 10], [2, 15, 11, 13, 14]], limits=[5, 5, 5], k=10) == 105',
    79: 'assert candidate(grid=[[1, 3, 5, 7, 9], [2, 4, 6, 8, 10], [11, 13, 15, 17, 19], [21, 23, 25, 27, 29]], limits=[1, 2, 3, 4], k=10) == 182',
    80: 'assert candidate(grid=[[100000, 100000], [100000, 100000], [100000, 100000]], limits=[1, 1, 1], k=3) == 300000',
    81: 'assert candidate(grid=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]], limits=[1, 1, 1, 1, 1], k=3) == 24',
    82: 'assert candidate(grid=[[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11, 12, 13, 14, 15]], limits=[1, 2, 3], k=6) == 66',
    83: 'assert candidate(grid=[[100000, 90000, 80000], [70000, 60000, 50000], [40000, 30000, 20000]], limits=[2, 2, 3], k=7) == 410000',
    84: 'assert candidate(grid=[[9, 8, 7, 6, 5], [4, 3, 2, 1, 0], [5, 6, 7, 8, 9]], limits=[3, 2, 3], k=6) == 48',
    85: 'assert candidate(grid=[[1, 1, 1, 1, 1], [2, 2, 2, 2, 2], [3, 3, 3, 3, 3], [4, 4, 4, 4, 4]], limits=[1, 2, 3, 4], k=10) == 30',
    86: 'assert candidate(grid=[[0, 0, 0], [0, 0, 0], [0, 0, 0]], limits=[2, 2, 2], k=5) == 0',
    88: 'assert candidate(grid=[[10, 20, 30, 40], [5, 15, 25, 35], [1, 9, 18, 27]], limits=[2, 3, 4], k=7) == 190',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
