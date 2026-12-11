"""
Validation for LeetCode problem: sum-of-variable-length-subarrays (question 3427, Easy)

Usage:
    python3 sum-of-variable-length-subarrays.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().subarraySum'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 90 of the CSV's 94 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [63, 69, 88, 92]
TESTS = {
    0: 'assert candidate(nums=[5, 4, 3, 2, 1]) == 38',
    1: 'assert candidate(nums=[50, 25, 50, 25, 50]) == 600',
    2: 'assert candidate(nums=[10, 5, 2, 3]) == 62',
    3: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 19',
    4: 'assert candidate(nums=[10, 9, 8, 7, 6]) == 130',
    5: 'assert candidate(nums=[1, 1, 1, 1, 1]) == 9',
    6: 'assert candidate(nums=[3, 1, 1, 2]) == 13',
    7: 'assert candidate(nums=[1, 1, 1, 1]) == 7',
    8: 'assert candidate(nums=[2, 3, 1]) == 11',
    9: 'assert candidate(nums=[10, 1, 10, 1, 10]) == 85',
    10: 'assert candidate(nums=[5, 5, 5, 5, 5]) == 75',
    11: 'assert candidate(nums=[5, 5, 5, 5, 5]) == 75',
    12: 'assert candidate(nums=[10, 10, 10]) == 60',
    13: 'assert candidate(nums=[1, 2, 3, 4, 5]) == 35',
    14: 'assert candidate(nums=[10, 9, 8, 7, 6]) == 130',
    15: 'assert candidate(nums=[100, 100, 100]) == 600',
    16: 'assert candidate(nums=[1, 2, 1, 2, 1]) == 15',
    17: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]) == 1496',
    18: 'assert candidate(nums=[50, 40, 30, 20, 10, 1, 2, 3, 4, 5]) == 635',
    19: 'assert candidate(nums=[100, 50, 25, 10, 5, 1]) == 806',
    20: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 22000',
    21: 'assert candidate(nums=[1, 2, 3, 4, 5, 1, 2, 3, 4, 5]) == 95',
    22: 'assert candidate(nums=[1, 2, 4, 8, 16, 32, 64, 128, 256, 512]) == 2036',
    23: 'assert candidate(nums=[1, 3, 1, 3, 1, 3, 1, 3, 1, 3]) == 53',
    24: 'assert candidate(nums=[100, 50, 25, 12, 6, 3, 1, 1, 1, 1]) == 861',
    25: 'assert candidate(nums=[10, 20, 30, 40, 50, 1, 2, 3, 4, 5]) == 635',
    26: 'assert candidate(nums=[5, 4, 3, 2, 1, 100, 99, 98, 97, 96, 95]) == 2193',
    27: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 550',
    28: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 54',
    29: 'assert candidate(nums=[1, 1, 2, 3, 5, 8, 13, 21, 34, 55]) == 364',
    30: 'assert candidate(nums=[10, 5, 1, 10, 5, 1, 10, 5, 1, 10]) == 232',
    31: 'assert candidate(nums=[100, 50, 25, 12, 6, 3, 1, 2, 4, 8]) == 988',
    32: 'assert candidate(nums=[10, 20, 10, 30, 10, 40, 10, 50, 10, 60]) == 1100',
    33: 'assert candidate(nums=[1, 2, 3, 4, 3, 2, 1, 2, 3, 4]) == 69',
    34: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50]) == 1100',
    35: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]) == 222',
    36: 'assert candidate(nums=[1, 3, 6, 10, 15, 21, 28, 36, 45, 55]) == 715',
    37: 'assert candidate(nums=[5, 3, 8, 6, 2, 7, 4, 1, 9, 10]) == 230',
    38: 'assert candidate(nums=[1, 2, 3, 2, 1, 3, 2, 1, 3, 2, 1, 3, 2, 1, 3, 2, 1, 3, 2, 1]) == 110',
    39: 'assert candidate(nums=[10, 1, 20, 2, 30, 3, 40, 4, 50, 5]) == 670',
    40: 'assert candidate(nums=[5, 4, 3, 2, 1, 1, 2, 3, 4, 5]) == 78',
    41: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 9640',
    42: 'assert candidate(nums=[1, 10, 2, 9, 3, 8, 4, 7, 5, 6, 11]) == 318',
    43: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91]) == 5335',
    44: 'assert candidate(nums=[1, 2, 3, 2, 1, 2, 3, 2, 1, 2, 3, 2, 1]) == 66',
    45: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 1]) == 2301',
    46: 'assert candidate(nums=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991]) == 54835',
    47: 'assert candidate(nums=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 3850',
    48: 'assert candidate(nums=[99, 98, 97, 96, 95, 94, 93, 92, 91, 90]) == 5280',
    49: 'assert candidate(nums=[10, 5, 3, 8, 2, 7, 1, 4, 6, 9]) == 233',
    50: 'assert candidate(nums=[1000, 500, 1000, 500, 1000, 500, 1000, 500, 1000, 500]) == 42500',
    51: 'assert candidate(nums=[10, 5, 2, 10, 5, 2, 10, 5, 2, 10]) == 274',
    52: 'assert candidate(nums=[20, 15, 10, 5, 1, 5, 10, 15, 20]) == 460',
    53: 'assert candidate(nums=[5, 3, 8, 6, 2, 7, 4, 9, 1, 10]) == 234',
    54: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 235',
    55: 'assert candidate(nums=[10, 5, 10, 5, 10, 5, 10, 5, 10, 5]) == 380',
    56: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == 385',
    57: 'assert candidate(nums=[1, 2, 4, 8, 16, 32, 64, 32, 16, 8, 4, 2, 1]) == 904',
    58: 'assert candidate(nums=[512, 256, 128, 64, 32, 16, 8, 4, 2, 1]) == 6293',
    59: 'assert candidate(nums=[1, 3, 2, 4, 5, 6, 7, 8, 9, 10]) == 221',
    60: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 220',
    61: 'assert candidate(nums=[2, 1, 2, 1, 2, 1, 2, 1, 2, 1]) == 37',
    62: 'assert candidate(nums=[10, 1, 2, 3, 4, 5, 6, 7, 8, 9]) == 265',
    64: 'assert candidate(nums=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 21000',
    65: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]) == 175',
    66: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 440',
    67: 'assert candidate(nums=[1, 3, 2, 4, 1, 2, 3, 4, 1, 2]) == 69',
    68: 'assert candidate(nums=[10, 20, 30, 20, 10, 20, 30, 20, 10, 20, 30, 20, 10, 20, 30, 20, 10, 20, 30, 20]) == 3960',
    70: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 1540',
    71: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 465',
    72: 'assert candidate(nums=[999, 998, 997, 996, 995, 994, 993, 992, 991, 990]) == 54780',
    73: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 19',
    74: 'assert candidate(nums=[5, 10, 5, 10, 5, 10, 5, 10, 5, 10]) == 375',
    75: 'assert candidate(nums=[1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100]) == 6465',
    76: 'assert candidate(nums=[10, 20, 30, 40, 50, 40, 30, 20, 10, 5]) == 1405',
    77: 'assert candidate(nums=[10, 100, 1000, 10, 100, 1000, 10, 100, 1000, 10]) == 17020',
    78: 'assert candidate(nums=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 5500',
    79: 'assert candidate(nums=[100, 1, 100, 1, 100, 1, 100, 1, 100, 1]) == 2015',
    80: 'assert candidate(nums=[100, 50, 25, 10, 5, 1, 100, 50, 25, 10]) == 2180',
    81: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2]) == 36',
    82: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3]) == 102',
    83: 'assert candidate(nums=[5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1, 5, 1]) == 219',
    84: 'assert candidate(nums=[50, 45, 40, 35, 30, 25, 20, 15, 10, 5]) == 1755',
    85: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 2200',
    86: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 225',
    87: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 39',
    89: 'assert candidate(nums=[100, 50, 25, 10, 5, 1, 1, 1, 1, 1]) == 814',
    90: 'assert candidate(nums=[1, 2, 3, 6, 1, 2, 3, 6, 1, 2, 3, 6, 1, 2, 3, 6, 1, 2, 3, 6]) == 226',
    91: 'assert candidate(nums=[1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000]) == 55000',
    93: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150]) == 6800',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
