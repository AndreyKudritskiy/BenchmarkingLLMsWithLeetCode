"""
Validation for LeetCode problem: eat-pizzas (question 3457, Medium)

Usage:
    python3 eat-pizzas.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxWeight'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 89 of the CSV's 103 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [1, 3, 15, 25, 30, 35, 38, 57, 71, 73, 75, 78, 83, 85]
TESTS = {
    0: 'assert candidate(pizzas=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]) == 320',
    2: 'assert candidate(pizzas=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 20',
    4: 'assert candidate(pizzas=[1, 3, 2, 4, 7, 6, 9, 8, 13, 12, 11, 10, 15, 14, 17, 16]) == 59',
    5: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8]) == 14',
    6: 'assert candidate(pizzas=[5, 5, 5, 5, 5, 5, 5, 5]) == 10',
    7: 'assert candidate(pizzas=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 15',
    8: 'assert candidate(pizzas=[2, 1, 1, 1, 1, 1, 1, 1]) == 3',
    9: 'assert candidate(pizzas=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]) == 106',
    10: 'assert candidate(pizzas=[5, 1, 9, 1, 5, 1, 9, 1, 5, 1, 9, 1, 5, 1, 9, 1]) == 32',
    11: 'assert candidate(pizzas=[3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5]) == 15',
    12: 'assert candidate(pizzas=[8, 7, 6, 5, 4, 3, 2, 1]) == 14',
    13: 'assert candidate(pizzas=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23]) == 61',
    14: 'assert candidate(pizzas=[1, 2, 3, 4, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]) == 390',
    16: 'assert candidate(pizzas=[1, 2, 3, 4, 2, 3, 4, 5, 3, 4, 5, 6, 4, 5, 6, 7, 5, 6, 7, 8, 6, 7, 8, 9, 7, 8, 9, 10, 8, 9, 10, 11]) == 72',
    17: 'assert candidate(pizzas=[34, 12, 45, 23, 67, 89, 21, 56, 78, 90, 32, 14, 67, 89, 12, 34]) == 324',
    18: 'assert candidate(pizzas=[8, 7, 6, 5, 4, 3, 2, 1, 16, 15, 14, 13, 12, 11, 10, 9]) == 55',
    19: 'assert candidate(pizzas=[1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]) == 26',
    20: 'assert candidate(pizzas=[29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14]) == 107',
    21: 'assert candidate(pizzas=[123, 456, 789, 101, 234, 567, 890, 12, 235, 468, 791, 13, 346, 579, 802, 14, 457, 690, 903, 15]) == 3963',
    22: 'assert candidate(pizzas=[1, 100000, 2, 99999, 3, 99998, 4, 99997, 5, 99996, 6, 99995, 7, 99994, 8, 99993, 9, 99992, 10, 99991]) == 499987',
    23: 'assert candidate(pizzas=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 44',
    24: 'assert candidate(pizzas=[100000, 90000, 80000, 70000, 60000, 50000, 40000, 30000]) == 180000',
    26: 'assert candidate(pizzas=[100000, 90000, 80000, 70000, 60000, 50000, 40000, 30000, 20000, 10000, 9000, 8000, 7000, 6000, 5000, 4000]) == 310000',
    27: 'assert candidate(pizzas=[2, 1, 3, 1, 4, 1, 5, 1, 6, 1, 7, 1, 8, 1, 9, 1]) == 27',
    28: 'assert candidate(pizzas=[8, 7, 6, 5, 4, 3, 2, 1, 16, 15, 14, 13, 24, 23, 22, 21, 32, 31, 30, 29, 40, 39, 38, 37]) == 203',
    29: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]) == 123',
    31: 'assert candidate(pizzas=[5, 1, 9, 3, 7, 2, 8, 4, 12, 6, 10, 11, 15, 13, 14, 16, 20, 17, 19, 18, 24, 21, 23, 22]) == 123',
    32: 'assert candidate(pizzas=[25, 15, 5, 35, 45, 30, 20, 10, 60, 55, 50, 40, 75, 70, 65, 60, 85, 80, 75, 70, 95, 90, 85, 80]) == 495',
    33: 'assert candidate(pizzas=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4, 3]) == 45',
    34: 'assert candidate(pizzas=[1, 2, 3, 4, 10, 9, 8, 7, 11, 12, 13, 14, 5, 6, 15, 16, 17, 18, 19, 20]) == 87',
    36: 'assert candidate(pizzas=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9]) == 72',
    37: 'assert candidate(pizzas=[100000, 90000, 80000, 70000, 60000, 50000, 40000, 30000, 20000, 10000, 1000, 900, 800, 700, 600, 500, 400, 300, 200, 100]) == 370000',
    39: 'assert candidate(pizzas=[4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9, 16, 15, 14, 13, 20, 19, 18, 17, 24, 23, 22, 21]) == 123',
    40: 'assert candidate(pizzas=[1, 2, 3, 4, 1000, 1001, 1002, 1003, 5, 6, 7, 8, 1004, 1005, 1006, 1007, 9, 10, 11, 12, 1008, 1009, 1010, 1011]) == 6045',
    41: 'assert candidate(pizzas=[3, 2, 1, 4, 7, 6, 5, 8, 11, 10, 9, 12, 15, 14, 13, 16, 19, 18, 17, 20, 23, 22, 21, 24]) == 123',
    42: 'assert candidate(pizzas=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20]) == 171',
    43: 'assert candidate(pizzas=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8]) == 58',
    44: 'assert candidate(pizzas=[5, 15, 10, 20, 25, 50, 40, 60, 30, 75, 65, 85, 45, 90, 80, 100]) == 335',
    45: 'assert candidate(pizzas=[8, 12, 15, 18, 1, 5, 7, 9, 21, 22, 23, 24, 3, 6, 11, 14]) == 83',
    46: 'assert candidate(pizzas=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 100, 90, 80, 70, 60, 50]) == 370',
    47: 'assert candidate(pizzas=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 440',
    48: 'assert candidate(pizzas=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 2, 6, 5, 3]) == 29',
    49: 'assert candidate(pizzas=[1, 2, 3, 4, 10, 9, 8, 7, 13, 12, 11, 10, 19, 18, 17, 16]) == 65',
    50: 'assert candidate(pizzas=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200]) == 870',
    51: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]) == 123',
    52: 'assert candidate(pizzas=[15, 10, 25, 30, 35, 20, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85]) == 295',
    53: 'assert candidate(pizzas=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32]) == 110',
    54: 'assert candidate(pizzas=[100000, 99999, 99998, 99997, 99996, 99995, 99994, 99993, 99992, 99991, 99990, 99989, 99988, 99987, 99986, 99985]) == 399991',
    55: 'assert candidate(pizzas=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 12, 11, 14, 13, 16, 15]) == 55',
    56: 'assert candidate(pizzas=[25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 135, 145, 155, 165, 175, 185, 195, 205, 215]) == 945',
    58: 'assert candidate(pizzas=[100000, 1, 99999, 2, 99998, 3, 99997, 4, 99996, 5, 99995, 6, 99994, 7, 99993, 8]) == 399991',
    59: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 87',
    60: 'assert candidate(pizzas=[4, 3, 2, 1, 12, 11, 10, 9, 16, 15, 14, 13, 20, 19, 18, 17, 24, 23, 22, 21, 28, 27, 26, 25, 32, 31, 30, 29]) == 197',
    61: 'assert candidate(pizzas=[50, 40, 30, 20, 10, 90, 80, 70, 60, 50, 40, 30, 20, 10, 90, 80]) == 320',
    62: 'assert candidate(pizzas=[15, 10, 5, 1, 20, 12, 6, 2, 25, 14, 7, 3, 30, 16, 8, 4, 35, 18, 9, 5, 40, 20, 10, 6, 45, 22, 11, 7, 50, 24, 12, 8]) == 253',
    63: 'assert candidate(pizzas=[4, 1, 3, 2, 8, 7, 6, 5, 12, 11, 10, 9, 16, 15, 14, 13]) == 55',
    64: 'assert candidate(pizzas=[100, 50, 150, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400]) == 4700',
    65: 'assert candidate(pizzas=[100, 1, 99, 2, 98, 3, 97, 4, 96, 5, 95, 6, 94, 7, 93, 8, 92, 9, 91, 10, 90, 11, 89, 12]) == 579',
    66: 'assert candidate(pizzas=[29, 15, 37, 12, 45, 23, 51, 34, 59, 28, 67, 41, 75, 50, 83, 62]) == 271',
    67: 'assert candidate(pizzas=[9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 11, 12, 13, 14, 15, 16]) == 55',
    68: 'assert candidate(pizzas=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160]) == 550',
    69: 'assert candidate(pizzas=[9, 8, 7, 6, 5, 4, 3, 2, 1, 16, 15, 14, 13, 12, 11, 10]) == 55',
    70: 'assert candidate(pizzas=[2, 3, 4, 5, 6, 7, 8, 9, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 32',
    72: 'assert candidate(pizzas=[1000, 900, 800, 700, 600, 500, 400, 300, 200, 100, 50, 40, 30, 20, 10, 5]) == 3100',
    74: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 87',
    76: 'assert candidate(pizzas=[1, 2, 3, 4, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200]) == 3900',
    77: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]) == 55',
    79: 'assert candidate(pizzas=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]) == 435',
    80: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]) == 340',
    81: 'assert candidate(pizzas=[50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000, 50000]) == 200000',
    82: 'assert candidate(pizzas=[100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000]) == 400000',
    84: 'assert candidate(pizzas=[1, 100000, 2, 99999, 3, 99998, 4, 99997, 5, 99996, 6, 99995, 7, 99994, 8, 99993, 9, 99992, 10, 99991]) == 499987',
    86: 'assert candidate(pizzas=[50, 20, 30, 10, 90, 80, 70, 60, 110, 120, 130, 140, 150, 160, 170, 180]) == 630',
    87: 'assert candidate(pizzas=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14]) == 87',
    88: 'assert candidate(pizzas=[1, 10, 100, 1000, 1, 10, 100, 1000, 1, 10, 100, 1000, 1, 10, 100, 1000]) == 3100',
    89: 'assert candidate(pizzas=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240]) == 1230',
    90: 'assert candidate(pizzas=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86, 85]) == 391',
    91: 'assert candidate(pizzas=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8]) == 58',
    92: 'assert candidate(pizzas=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160]) == 550',
    93: 'assert candidate(pizzas=[30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11]) == 137',
    94: 'assert candidate(pizzas=[1, 2, 3, 4, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5]) == 87',
    95: 'assert candidate(pizzas=[8, 8, 8, 8, 7, 7, 7, 7, 6, 6, 6, 6, 5, 5, 5, 5, 4, 4, 4, 4, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1]) == 58',
    96: 'assert candidate(pizzas=[1, 100000, 2, 99999, 3, 99998, 4, 99997, 5, 99996, 6, 99995, 7, 99994, 8, 99993]) == 399991',
    97: 'assert candidate(pizzas=[10, 20, 15, 10, 25, 30, 35, 40, 5, 45, 50, 55, 60, 65, 70, 75]) == 255',
    98: 'assert candidate(pizzas=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]) == 218',
    99: 'assert candidate(pizzas=[100000, 1, 99999, 2, 99998, 3, 99997, 4, 99996, 5, 99995, 6, 99994, 7, 99993, 8, 99992, 9, 99991, 10, 99990, 11, 99989, 12]) == 599979',
    100: 'assert candidate(pizzas=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8]) == 29',
    101: 'assert candidate(pizzas=[100, 200, 150, 300, 10, 20, 30, 40, 1000, 2000, 1500, 3000, 5, 15, 25, 35]) == 6200',
    102: 'assert candidate(pizzas=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 11, 12, 13, 14, 15, 16]) == 55',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
