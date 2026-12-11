"""
Validation for LeetCode problem: minimum-cost-to-divide-array-into-subarrays (question 3500, Hard)

Usage:
    python3 minimum-cost-to-divide-array-into-subarrays.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minimumCost'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 106 of the CSV's 108 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [61, 76]
TESTS = {
    0: 'assert candidate(nums=[1], cost=[1], k=1) == 2',
    1: 'assert candidate(nums=[4, 8, 5, 1, 14, 2, 2, 12, 1], cost=[7, 2, 8, 4, 2, 2, 1, 1, 2], k=7) == 985',
    2: 'assert candidate(nums=[1, 2, 3, 4, 5], cost=[5, 4, 3, 2, 1], k=2) == 130',
    3: 'assert candidate(nums=[3, 1, 4], cost=[4, 6, 6], k=1) == 110',
    4: 'assert candidate(nums=[10, 20, 30], cost=[1, 2, 3], k=5) == 315',
    5: 'assert candidate(nums=[5, 5, 5, 5, 5], cost=[5, 5, 5, 5, 5], k=10) == 825',
    6: 'assert candidate(nums=[1, 2, 3, 4, 5], cost=[1, 1, 1, 1, 1], k=2) == 59',
    7: 'assert candidate(nums=[10, 10, 10], cost=[10, 10, 10], k=5) == 900',
    8: 'assert candidate(nums=[10, 10, 10], cost=[10, 10, 10], k=10) == 1100',
    9: 'assert candidate(nums=[5, 3, 8, 9, 2], cost=[2, 4, 3, 5, 1], k=3) == 341',
    10: 'assert candidate(nums=[1, 2, 3, 4, 5], cost=[5, 4, 3, 2, 1], k=3) == 155',
    11: 'assert candidate(nums=[10, 20, 30], cost=[100, 200, 300], k=5) == 31500',
    12: 'assert candidate(nums=[5, 5, 5, 5], cost=[1, 1, 1, 1], k=2) == 69',
    13: 'assert candidate(nums=[1, 2, 3], cost=[1, 1, 1], k=1) == 16',
    14: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], cost=[50, 45, 40, 35, 30, 25, 20, 15, 10, 5], k=50) == 46700',
    15: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1], k=50) == 18550',
    16: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5], cost=[4, 6, 6, 3, 2, 1, 5, 7, 8], k=5) == 1289',
    17: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2], cost=[1, 2, 1, 2, 1, 2, 1, 2], k=4) == 177',
    18: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=15) == 2285',
    19: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[9, 8, 7, 6, 5, 4, 3, 2, 1], k=10) == 798',
    20: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 425',
    21: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], cost=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], k=50) == 1853000',
    22: 'assert candidate(nums=[999, 998, 997, 996, 995], cost=[1000, 1000, 1000, 1000, 1000], k=1000) == 25952000',
    23: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=1) == 17401',
    24: 'assert candidate(nums=[9, 9, 9, 9, 9, 9, 9, 9, 9, 9], cost=[9, 9, 9, 9, 9, 9, 9, 9, 9, 9], k=1) == 4950',
    25: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=1) == 1179',
    26: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 1402',
    27: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 7, 9, 3, 2, 3, 8, 4, 6], cost=[6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6], k=1) == 6270',
    28: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9], cost=[9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3, 2], k=7) == 2829',
    29: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9], k=1) == 1901',
    30: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 22055',
    31: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=15) == 2285',
    32: 'assert candidate(nums=[5, 10, 15, 20, 25], cost=[2, 4, 6, 8, 10], k=5) == 1800',
    33: 'assert candidate(nums=[999, 998, 997, 996, 995, 994, 993, 992, 991, 990], cost=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991], k=1000) == 84261650',
    34: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], cost=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 5011',
    35: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1], k=7) == 3817',
    36: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=5) == 2705',
    37: 'assert candidate(nums=[100, 200, 300, 400, 500], cost=[10, 20, 30, 40, 50], k=50) == 162500',
    38: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3], cost=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100], k=10) == 36700',
    39: 'assert candidate(nums=[5, 5, 5, 5, 5], cost=[1, 2, 3, 4, 5], k=10) == 525',
    40: 'assert candidate(nums=[5, 5, 5, 5, 5, 5], cost=[10, 10, 10, 10, 10, 10], k=5) == 1750',
    41: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=10) == 200',
    42: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[1, 2, 3, 4, 5], k=10) == 1800',
    43: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], cost=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], k=10) == 1740100',
    44: 'assert candidate(nums=[9, 7, 5, 3, 1], cost=[9, 7, 5, 3, 1], k=2) == 505',
    45: 'assert candidate(nums=[500, 500, 500, 500, 500, 500, 500, 500, 500, 500], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=500) == 270500',
    46: 'assert candidate(nums=[1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000, 1], cost=[1, 1000, 1, 1000, 1, 1000, 1, 1000, 1, 1000], k=1000) == 26043017',
    47: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 434',
    48: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 369',
    49: 'assert candidate(nums=[5, 3, 8, 1, 9], cost=[2, 3, 4, 1, 5], k=3) == 345',
    50: 'assert candidate(nums=[5, 4, 3, 2, 1], cost=[5, 4, 3, 2, 1], k=3) == 232',
    51: 'assert candidate(nums=[5, 4, 3, 2, 1], cost=[10, 20, 30, 40, 50], k=5) == 3000',
    52: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[5, 4, 3, 2, 1], k=5) == 875',
    53: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9], k=3) == 2100',
    54: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3], cost=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3], k=3) == 2655',
    55: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], cost=[20, 18, 16, 14, 12, 10, 8, 6, 4, 2], k=100) == 18820',
    56: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[5, 4, 3, 2, 1], k=5) == 875',
    57: 'assert candidate(nums=[1, 10, 1, 10, 1, 10, 1, 10, 1, 10], cost=[10, 1, 10, 1, 10, 1, 10, 1, 10, 1], k=30) == 4052',
    58: 'assert candidate(nums=[100, 100, 100, 100, 100, 100, 100], cost=[1, 1, 1, 1, 1, 1, 1], k=100) == 4600',
    59: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=50) == 3690',
    60: 'assert candidate(nums=[1, 10, 1, 10, 1, 10, 1, 10], cost=[10, 1, 10, 1, 10, 1, 10, 1], k=2) == 1041',
    62: 'assert candidate(nums=[5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], cost=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5], k=25) == 25751',
    63: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], cost=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=5) == 2125',
    64: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5], cost=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110], k=7) == 30420',
    65: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 295',
    66: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], cost=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=10) == 3019',
    67: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], cost=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=7) == 5537',
    68: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=10) == 10152',
    69: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 2255',
    70: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], k=7) == 8542',
    71: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], cost=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=10) == 15636',
    72: 'assert candidate(nums=[1, 3, 2, 4, 5, 6, 7, 8, 9], cost=[9, 8, 7, 6, 5, 4, 3, 2, 1], k=15) == 1713',
    73: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=3) == 3706',
    74: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 425',
    75: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 85',
    77: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=10) == 1868',
    78: 'assert candidate(nums=[1, 3, 2, 4, 5, 6, 7, 8, 9, 10], cost=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], k=3) == 22850',
    79: 'assert candidate(nums=[5, 3, 8, 9, 2], cost=[2, 3, 1, 4, 5], k=3) == 385',
    80: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=20) == 3821',
    81: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90], cost=[10, 10, 10, 10, 10, 10, 10, 10, 10], k=5) == 18550',
    82: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1], k=3) == 378',
    83: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], cost=[2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1], k=2) == 673',
    84: 'assert candidate(nums=[10, 20, 30, 40, 50, 60], cost=[60, 50, 40, 30, 20, 10], k=3) == 14280',
    85: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1], cost=[1, 2, 3, 4, 5, 6, 7, 8, 9], k=1) == 1901',
    86: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=15) == 1615',
    87: 'assert candidate(nums=[500, 500, 500, 500, 500, 500, 500, 500, 500, 500], cost=[1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000], k=500) == 42500000',
    88: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[5, 4, 3, 2, 1], k=10) == 1050',
    89: 'assert candidate(nums=[7, 10, 4, 3, 20, 15], cost=[2, 3, 4, 5, 6, 7], k=10) == 1483',
    90: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], k=5) == 1440',
    91: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], k=2) == 7040',
    92: 'assert candidate(nums=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=1) == 3905',
    93: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1], k=7) == 3817',
    94: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], cost=[19, 17, 15, 13, 11, 9, 7, 5, 3, 1], k=1) == 2396',
    95: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90], cost=[9, 8, 7, 6, 5, 4, 3, 2, 1], k=10) == 6420',
    96: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], cost=[2, 3, 4, 5, 6, 7, 8, 9, 10, 11], k=7) == 2107',
    97: 'assert candidate(nums=[6, 2, 5, 8, 1, 4, 7, 3], cost=[4, 1, 3, 2, 5, 6, 1, 2], k=2) == 626',
    98: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], cost=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=20) == 8312',
    99: 'assert candidate(nums=[5, 10, 15, 20, 25, 30], cost=[2, 3, 5, 7, 11, 13], k=20) == 4545',
    100: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], cost=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], k=5) == 1860',
    101: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19], cost=[19, 17, 13, 11, 7, 5, 3, 2], k=15) == 3355',
    102: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2], cost=[2, 3, 2, 3, 2, 3, 2, 3, 2, 3], k=2) == 341',
    103: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], cost=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], k=20) == 213400',
    104: 'assert candidate(nums=[7, 1, 5, 3, 6, 4], cost=[10, 20, 30, 40, 50, 60], k=5) == 6060',
    105: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], cost=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=5) == 144',
    106: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[1, 2, 3, 4, 5], k=10) == 1800',
    107: 'assert candidate(nums=[10, 20, 30, 40, 50], cost=[1, 2, 3, 4, 5], k=5) == 1625',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
