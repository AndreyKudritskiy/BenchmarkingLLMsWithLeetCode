"""
Validation for LeetCode problem: sum-of-good-numbers (question 3452, Easy)

Usage:
    python3 sum-of-good-numbers.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().sumOfGoodNumbers'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 104 of the CSV's 109 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [57, 67, 70, 76, 95]
TESTS = {
    0: 'assert candidate(nums=[2, 1], k=1) == 2',
    1: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], k=2) == 14',
    2: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=3) == 27',
    3: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=1) == 10',
    4: 'assert candidate(nums=[1, 3, 2, 1, 5, 4], k=2) == 12',
    5: 'assert candidate(nums=[5, 1, 4, 1, 5, 9, 2, 6], k=2) == 19',
    6: 'assert candidate(nums=[5, 6, 7, 8, 9, 10, 11, 12], k=3) == 33',
    7: 'assert candidate(nums=[5, 6, 7, 8, 9, 10], k=3) == 27',
    8: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=2) == 19',
    9: 'assert candidate(nums=[5, 4, 3, 2, 1], k=1) == 5',
    10: 'assert candidate(nums=[5, 4, 3, 2, 1], k=2) == 9',
    11: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=4) == 34',
    12: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], k=3) == 270',
    13: 'assert candidate(nums=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10], k=3) == 270',
    14: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=2) == 19',
    15: 'assert candidate(nums=[10, 20, 30, 40, 50], k=1) == 50',
    16: 'assert candidate(nums=[10, 9, 8, 7, 6, 5], k=2) == 19',
    17: 'assert candidate(nums=[20, 18, 16, 14, 12, 10, 8, 6, 4, 2, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19], k=4) == 132',
    18: 'assert candidate(nums=[1, 3, 5, 7, 9, 7, 5, 3, 1], k=2) == 9',
    19: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99], k=15) == 1275',
    20: 'assert candidate(nums=[7, 2, 3, 10, 1, 4, 8, 6, 9, 5, 11, 12, 13, 4, 7, 2, 5, 9, 10, 8, 6, 3, 4, 5], k=4) == 91',
    21: 'assert candidate(nums=[5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 15, 14, 13, 12, 11, 20, 19, 18, 17, 16], k=4) == 104',
    22: 'assert candidate(nums=[10, 20, 30, 40, 50, 40, 30, 20, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 9], k=4) == 160',
    23: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 0',
    24: 'assert candidate(nums=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991, 990, 989, 988, 987, 986], k=5) == 4990',
    25: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 8, 9], k=4) == 60',
    26: 'assert candidate(nums=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10], k=2) == 190',
    27: 'assert candidate(nums=[300, 200, 100, 400, 300, 200, 100, 500, 400, 300, 200, 100], k=3) == 1600',
    28: 'assert candidate(nums=[5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1], k=2) == 0',
    29: 'assert candidate(nums=[10, 20, 10, 20, 10, 20, 10, 20, 10, 20, 10, 20, 10, 20, 10, 20, 10, 20, 10, 20], k=4) == 0',
    30: 'assert candidate(nums=[30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 140',
    31: 'assert candidate(nums=[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21], k=3) == 60',
    32: 'assert candidate(nums=[1, 3, 2, 4, 3, 5, 4, 6, 5, 7, 6, 8, 7, 9, 8, 10, 9, 11, 10, 12], k=3) == 23',
    33: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 0',
    34: 'assert candidate(nums=[50, 45, 60, 55, 70, 65, 80, 75, 90, 85, 100, 95, 110, 105, 120, 115, 130, 125, 140, 135], k=4) == 530',
    35: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], k=3) == 33',
    36: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=4) == 28',
    37: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150], k=6) == 750',
    38: 'assert candidate(nums=[1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000], k=2) == 0',
    39: 'assert candidate(nums=[3, 6, 1, 5, 9, 4, 7, 8, 2, 10, 12, 11, 13, 15, 14, 17, 16, 19, 18, 20], k=5) == 95',
    40: 'assert candidate(nums=[1, 100, 2, 99, 3, 98, 4, 97, 5, 96, 6, 95, 7, 94, 8, 93, 9, 92, 10, 91], k=5) == 955',
    41: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=3) == 0',
    42: 'assert candidate(nums=[10, 20, 30, 40, 50, 40, 30, 20, 10, 5, 15, 25, 35, 45, 55], k=5) == 325',
    43: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 0',
    44: 'assert candidate(nums=[1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1], k=5) == 45',
    45: 'assert candidate(nums=[1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4], k=4) == 30',
    46: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=3) == 57',
    47: 'assert candidate(nums=[1, 3, 2, 1, 5, 4, 3, 2, 1, 5, 4, 3, 2, 1, 5], k=2) == 26',
    48: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=4) == 74',
    49: 'assert candidate(nums=[1, 3, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], k=6) == 135',
    50: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], k=5) == 65',
    51: 'assert candidate(nums=[500, 400, 300, 200, 100, 200, 300, 400, 500, 400, 300, 200, 100], k=4) == 2200',
    52: 'assert candidate(nums=[7, 10, 4, 3, 20, 15, 8, 25, 5, 12], k=3) == 59',
    53: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], k=2) == 0',
    54: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=5) == 90',
    55: 'assert candidate(nums=[50, 60, 50, 70, 50, 80, 50, 90, 50, 100, 50, 110, 50, 120, 50, 130, 50, 140, 50, 150, 50, 160, 50, 170, 50, 180, 50, 190, 50, 200], k=3) == 1950',
    56: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], k=5) == 140',
    58: 'assert candidate(nums=[5, 1, 4, 2, 3, 7, 6, 8, 9, 10, 11, 12, 13, 14, 15], k=3) == 47',
    59: 'assert candidate(nums=[50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50], k=5) == 0',
    60: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], k=2) == 0',
    61: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 10, 20, 30, 40, 50], k=5) == 400',
    62: 'assert candidate(nums=[5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], k=4) == 47',
    63: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86, 85, 84, 83, 82, 81, 80, 79, 78, 77, 76, 75, 74, 73, 72, 71, 70], k=10) == 955',
    64: 'assert candidate(nums=[5, 8, 6, 7, 9, 3, 4, 10, 2, 11, 12, 13, 14, 15, 16, 17], k=3) == 61',
    65: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=20) == 0',
    66: 'assert candidate(nums=[10, 20, 30, 25, 15, 40, 35, 50, 45, 60, 55, 70, 65, 80, 75, 90, 85, 100, 95, 110], k=5) == 480',
    68: 'assert candidate(nums=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=3) == 57',
    69: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23], k=4) == 80',
    71: 'assert candidate(nums=[5, 10, 5, 15, 5, 20, 5, 25, 5, 30, 5, 35, 5, 40, 5, 45, 5, 50, 5, 55, 5, 60, 5, 65, 5, 70, 5, 75, 5, 80, 5, 85, 5, 90, 5, 95, 5, 100], k=2) == 100',
    72: 'assert candidate(nums=[10, 20, 15, 30, 25, 40, 35, 50, 45, 60, 55, 70, 65, 80, 75], k=3) == 220',
    73: 'assert candidate(nums=[1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1], k=2) == 0',
    74: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=3) == 54',
    75: 'assert candidate(nums=[999, 998, 997, 996, 995, 994, 993, 992, 991, 990, 989, 988, 987, 986, 985], k=3) == 2994',
    77: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], k=5) == 80',
    78: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], k=4) == 54',
    79: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=5) == 90',
    80: 'assert candidate(nums=[50, 25, 75, 20, 80, 10, 90, 5, 100, 55, 60, 65, 70, 75, 80, 85, 95, 100, 105, 110], k=4) == 645',
    81: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], k=2) == 0',
    82: 'assert candidate(nums=[100, 200, 150, 250, 200, 300, 250, 350, 300, 400], k=2) == 700',
    83: 'assert candidate(nums=[7, 8, 9, 10, 5, 6, 7, 8, 9, 10], k=3) == 54',
    84: 'assert candidate(nums=[1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000], k=3) == 8000',
    85: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=2) == 0',
    86: 'assert candidate(nums=[100, 1, 200, 2, 300, 3, 400, 4, 500, 5, 600, 6, 700, 7, 800, 8, 900, 9], k=2) == 909',
    87: 'assert candidate(nums=[5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5], k=2) == 0',
    88: 'assert candidate(nums=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 5, 15, 25, 35, 45], k=5) == 480',
    89: 'assert candidate(nums=[200, 100, 300, 50, 400, 150, 600, 250, 700, 350, 800, 450], k=2) == 1350',
    90: 'assert candidate(nums=[1, 2, 3, 2, 1, 4, 5, 4, 3, 2, 1, 6, 7, 6, 5, 4, 3, 2, 1, 8], k=2) == 23',
    91: 'assert candidate(nums=[1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1, 2, 3, 4, 3, 2, 1], k=2) == 12',
    92: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145, 150], k=7) == 945',
    93: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=2) == 0',
    94: 'assert candidate(nums=[1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5], k=2) == 0',
    96: 'assert candidate(nums=[25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=6) == 135',
    97: 'assert candidate(nums=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 90',
    98: 'assert candidate(nums=[8, 6, 4, 2, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99], k=10) == 900',
    99: 'assert candidate(nums=[8, 12, 4, 16, 2, 20, 6, 22, 10, 24, 14, 26, 18, 28, 21], k=4) == 101',
    100: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35], k=7) == 224',
    101: 'assert candidate(nums=[50, 40, 30, 20, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110], k=4) == 470',
    102: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86, 85, 84, 83, 82, 81, 80, 79, 78, 77, 76, 75, 74, 73, 72, 71, 70, 69, 68, 67, 66, 65, 64, 63, 62, 61, 60, 59, 58, 57, 56, 55, 54, 53, 52, 51, 50], k=10) == 955',
    103: 'assert candidate(nums=[99, 100, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86], k=5) == 490',
    104: 'assert candidate(nums=[150, 145, 140, 135, 130, 125, 120, 115, 110, 105, 100, 95, 90, 85, 80, 75, 70, 65, 60, 55, 50, 45, 40, 35, 30, 25, 20, 15, 10, 5], k=5) == 700',
    105: 'assert candidate(nums=[1, 3, 2, 4, 3, 5, 4, 6, 5, 7, 6, 8, 7, 9, 8, 10, 9, 11, 10, 12], k=2) == 22',
    106: 'assert candidate(nums=[5, 4, 3, 2, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=6) == 110',
    107: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=2) == 0',
    108: 'assert candidate(nums=[500, 400, 300, 200, 100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90], k=7) == 1697',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
