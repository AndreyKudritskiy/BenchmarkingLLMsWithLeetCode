"""
Validation for LeetCode problem: count-beautiful-numbers (question 3490, Hard)

Usage:
    python3 count-beautiful-numbers.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().beautifulNumbers'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 89 of the CSV's 92 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [30, 41, 43]
TESTS = {
    0: 'assert candidate(l=999, r=999) == 1',
    1: 'assert candidate(l=1, r=9) == 9',
    2: 'assert candidate(l=900, r=1000) == 35',
    3: 'assert candidate(l=789, r=890) == 35',
    4: 'assert candidate(l=500, r=5000) == 1800',
    5: 'assert candidate(l=5, r=50) == 13',
    6: 'assert candidate(l=100, r=200) == 32',
    7: 'assert candidate(l=50, r=100) == 9',
    8: 'assert candidate(l=10, r=20) == 2',
    9: 'assert candidate(l=999, r=1001) == 3',
    10: 'assert candidate(l=1, r=999999999) == 670349658',
    11: 'assert candidate(l=990, r=1000) == 3',
    12: 'assert candidate(l=100000000, r=100000000) == 1',
    13: 'assert candidate(l=123, r=456) == 110',
    14: 'assert candidate(l=1, r=1) == 1',
    15: 'assert candidate(l=300, r=500) == 70',
    16: 'assert candidate(l=99999, r=100001) == 2',
    17: 'assert candidate(l=100, r=150) == 19',
    18: 'assert candidate(l=1, r=15) == 10',
    19: 'assert candidate(l=1000, r=10000) == 3676',
    20: 'assert candidate(l=111, r=222) == 33',
    21: 'assert candidate(l=1000, r=1010) == 11',
    22: 'assert candidate(l=50, r=55) == 1',
    23: 'assert candidate(l=100000, r=200000) == 52892',
    24: 'assert candidate(l=100000, r=150000) == 29004',
    25: 'assert candidate(l=999999, r=1000001) == 2',
    26: 'assert candidate(l=123456, r=654321) == 288118',
    27: 'assert candidate(l=1, r=1000000) == 534358',
    28: 'assert candidate(l=333333, r=444444) == 59841',
    29: 'assert candidate(l=90000000, r=99999999) == 6259058',
    31: 'assert candidate(l=7654321, r=8765432) == 646518',
    32: 'assert candidate(l=1000000, r=10000000) == 5311175',
    33: 'assert candidate(l=987654, r=987664) == 3',
    34: 'assert candidate(l=10000000, r=10001000) == 1001',
    35: 'assert candidate(l=10000000, r=20000000) == 6285218',
    36: 'assert candidate(l=999999990, r=999999999) == 2',
    37: 'assert candidate(l=999999, r=999999) == 0',
    38: 'assert candidate(l=888888, r=999999) == 57963',
    39: 'assert candidate(l=99999999, r=100000000) == 1',
    40: 'assert candidate(l=5000, r=75000) == 33900',
    42: 'assert candidate(l=777777, r=888888) == 58602',
    44: 'assert candidate(l=999999, r=9999999) == 5311174',
    45: 'assert candidate(l=500000, r=510000) == 10001',
    46: 'assert candidate(l=987654321, r=987654321) == 1',
    47: 'assert candidate(l=123456789, r=234567890) == 73969442',
    48: 'assert candidate(l=2000000, r=2010000) == 10001',
    49: 'assert candidate(l=100000, r=1000000) == 486888',
    50: 'assert candidate(l=10000000, r=10000000) == 1',
    51: 'assert candidate(l=555555555, r=555555555) == 0',
    52: 'assert candidate(l=1000000, r=1001000) == 1001',
    53: 'assert candidate(l=500000, r=999999) == 270652',
    54: 'assert candidate(l=100000000, r=300000000) == 134174863',
    55: 'assert candidate(l=1000000, r=3000000) == 1175795',
    56: 'assert candidate(l=456789, r=456789123) == 304015671',
    57: 'assert candidate(l=123456, r=123567) == 46',
    58: 'assert candidate(l=56789, r=567890) == 276722',
    59: 'assert candidate(l=88888888, r=99999999) == 6902887',
    60: 'assert candidate(l=50000000, r=60000000) == 6522427',
    61: 'assert candidate(l=500000000, r=501000000) == 1000001',
    62: 'assert candidate(l=1234567, r=12345678) == 6951395',
    63: 'assert candidate(l=12345, r=67890) == 26696',
    64: 'assert candidate(l=98765432, r=98765432) == 0',
    65: 'assert candidate(l=8000000, r=8100000) == 100001',
    66: 'assert candidate(l=456789, r=987654) == 286642',
    67: 'assert candidate(l=1234567, r=8765432) == 4438756',
    68: 'assert candidate(l=555555, r=666666) == 61137',
    69: 'assert candidate(l=5000000, r=6000000) == 609303',
    70: 'assert candidate(l=50000, r=55000) == 2738',
    71: 'assert candidate(l=1000000, r=1010000) == 10001',
    72: 'assert candidate(l=800000, r=900000) == 53367',
    73: 'assert candidate(l=500000000, r=550000000) == 36195523',
    74: 'assert candidate(l=500000, r=550000) == 30521',
    75: 'assert candidate(l=10000000, r=100000000) == 57110376',
    76: 'assert candidate(l=111111, r=222222) == 58091',
    77: 'assert candidate(l=100000000, r=111111111) == 11111111',
    78: 'assert candidate(l=800000, r=801000) == 1001',
    79: 'assert candidate(l=100000000, r=200000000) == 66911398',
    80: 'assert candidate(l=500000, r=600000) == 55997',
    81: 'assert candidate(l=999900, r=1000100) == 124',
    82: 'assert candidate(l=123456789, r=123456789) == 1',
    83: 'assert candidate(l=100000, r=999999) == 486887',
    84: 'assert candidate(l=111111111, r=222222222) == 73867777',
    85: 'assert candidate(l=8000000, r=8999999) == 583871',
    86: 'assert candidate(l=987654, r=987654) == 0',
    87: 'assert candidate(l=999000, r=1001000) == 1335',
    88: 'assert candidate(l=123, r=987654321) == 662795385',
    89: 'assert candidate(l=100000, r=500000) == 216236',
    90: 'assert candidate(l=77777777, r=88888888) == 6956761',
    91: 'assert candidate(l=5000000, r=5010000) == 10001',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
