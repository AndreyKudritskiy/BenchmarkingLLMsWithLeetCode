"""
Validation for LeetCode problem: transform-array-by-parity (question 3467, Easy)

Usage:
    python3 transform-array-by-parity.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().transformArray'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 92 of the CSV's 104 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [9, 20, 27, 30, 47, 48, 61, 80, 82, 84, 89, 102]
TESTS = {
    0: 'assert candidate(nums=[111, 222, 333, 444, 555, 666, 777, 888, 999]) == [0, 0, 0, 0, 1, 1, 1, 1, 1]',
    1: 'assert candidate(nums=[4, 3, 2, 1]) == [0, 0, 1, 1]',
    2: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    3: 'assert candidate(nums=[2, 4, 6, 8, 10]) == [0, 0, 0, 0, 0]',
    4: 'assert candidate(nums=[1, 3, 5, 7, 9]) == [1, 1, 1, 1, 1]',
    5: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    6: 'assert candidate(nums=[1, 5, 1, 4, 2]) == [0, 0, 1, 1, 1]',
    7: 'assert candidate(nums=[1000, 999, 998, 997, 996]) == [0, 0, 0, 1, 1]',
    8: 'assert candidate(nums=[5, 5, 5, 5, 5]) == [1, 1, 1, 1, 1]',
    10: 'assert candidate(nums=[999, 888, 777, 666, 555]) == [0, 0, 1, 1, 1]',
    11: 'assert candidate(nums=[8, 6, 4, 2]) == [0, 0, 0, 0]',
    12: 'assert candidate(nums=[10, 21, 32, 43, 54]) == [0, 0, 0, 1, 1]',
    13: 'assert candidate(nums=[100, 200, 300, 400, 500]) == [0, 0, 0, 0, 0]',
    14: 'assert candidate(nums=[11, 22, 33, 44, 55, 66, 77, 88, 99, 100]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    15: 'assert candidate(nums=[50, 25, 75, 100, 125, 150, 175, 200]) == [0, 0, 0, 0, 1, 1, 1, 1]',
    16: 'assert candidate(nums=[999, 888, 777, 666, 555, 444, 333, 222, 111]) == [0, 0, 0, 0, 1, 1, 1, 1, 1]',
    17: 'assert candidate(nums=[7, 11, 13, 17, 19]) == [1, 1, 1, 1, 1]',
    18: 'assert candidate(nums=[10, 15, 20, 25, 30]) == [0, 0, 0, 1, 1]',
    19: 'assert candidate(nums=[1000, 999, 1, 2, 998, 3, 997, 4, 996, 5]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    21: 'assert candidate(nums=[333, 222, 555, 444, 777, 666, 999, 888, 111, 10]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    22: 'assert candidate(nums=[101, 2, 203, 4, 305, 6, 407, 8, 509, 10, 611, 12, 713, 14, 815]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    23: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    24: 'assert candidate(nums=[2, 3, 2, 3, 2, 3, 2, 3, 2, 3]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    25: 'assert candidate(nums=[7, 14, 21, 28, 35, 42, 49, 56, 63, 70]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    26: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    28: 'assert candidate(nums=[100, 150, 200, 250, 300, 350, 400, 450, 500, 550]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]',
    29: 'assert candidate(nums=[300, 299, 298, 297, 296, 295, 294, 293, 292, 291, 290, 289, 288, 287, 286, 285, 284, 283, 282, 281]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    31: 'assert candidate(nums=[111, 222, 333, 444, 555, 666, 777, 888, 999, 1000]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    32: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    33: 'assert candidate(nums=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    34: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    35: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    36: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1, 3, 5, 7, 9]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    37: 'assert candidate(nums=[999, 500, 301, 702, 101, 604, 805, 206, 407, 1]) == [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    38: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86, 85, 84, 83, 82, 81]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    39: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]) == [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    40: 'assert candidate(nums=[23, 42, 61, 82, 103, 124, 145, 166, 187, 208, 229, 250, 271, 292, 313, 334, 355, 376, 397, 418]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    41: 'assert candidate(nums=[231, 232, 233, 234, 235, 236, 237, 238, 239, 240]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    42: 'assert candidate(nums=[101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    43: 'assert candidate(nums=[2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3, 2, 3]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    44: 'assert candidate(nums=[112, 111, 110, 99, 88, 77, 66, 55, 44, 33, 22, 11]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    45: 'assert candidate(nums=[1, 100, 2, 99, 3, 98, 4, 97, 5, 96, 6, 95, 7, 94, 8, 93]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    46: 'assert candidate(nums=[550, 549, 548, 547, 546, 545, 544, 543, 542, 541]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    49: 'assert candidate(nums=[89, 88, 87, 86, 85, 84, 83, 82, 81, 80, 79, 78, 77, 76, 75]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    50: 'assert candidate(nums=[999, 888, 777, 666, 555, 444, 333, 222, 111, 1]) == [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    51: 'assert candidate(nums=[1, 2, 1, 3, 2, 4, 3, 5, 4, 6, 5, 7, 6, 8, 7, 9, 8, 10]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    52: 'assert candidate(nums=[11, 22, 33, 44, 55, 66, 77, 88, 99, 100]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    53: 'assert candidate(nums=[11, 22, 33, 44, 55, 66, 77, 88, 99, 110, 111, 112]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    54: 'assert candidate(nums=[13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    55: 'assert candidate(nums=[111, 222, 333, 444, 555, 666, 777, 888, 999]) == [0, 0, 0, 0, 1, 1, 1, 1, 1]',
    56: 'assert candidate(nums=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991, 990, 989, 988, 987, 986, 985, 984, 983, 982, 981]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    57: 'assert candidate(nums=[23, 42, 55, 60, 71, 88, 99, 100]) == [0, 0, 0, 0, 1, 1, 1, 1]',
    58: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    59: 'assert candidate(nums=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    60: 'assert candidate(nums=[101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    62: 'assert candidate(nums=[50, 49, 48, 47, 46, 45, 44, 43, 42, 41, 40, 39, 38, 37, 36, 35, 34, 33, 32, 31]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    63: 'assert candidate(nums=[100, 2, 300, 4, 500, 6, 700, 8, 900, 10, 101, 202, 303, 404, 505]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1]',
    64: 'assert candidate(nums=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    65: 'assert candidate(nums=[25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    66: 'assert candidate(nums=[100, 200, 300, 400, 500, 501, 601, 701, 801, 901]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    67: 'assert candidate(nums=[500, 501, 502, 503, 504, 505, 506, 507, 508, 509, 510]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    68: 'assert candidate(nums=[50, 49, 48, 47, 46, 45, 44, 43, 42, 41]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    69: 'assert candidate(nums=[25, 50, 75, 100, 125, 150, 175, 200, 225, 250, 275, 300]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    70: 'assert candidate(nums=[500, 501, 502, 503, 504, 505, 506, 507, 508, 509, 510, 511, 512, 513, 514]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1]',
    71: 'assert candidate(nums=[3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    72: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    73: 'assert candidate(nums=[59, 42, 68, 13, 99, 22, 71, 35, 58, 89, 66, 42]) == [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    74: 'assert candidate(nums=[100, 200, 300, 400, 500, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    75: 'assert candidate(nums=[33, 66, 99, 132, 165, 198, 231, 264, 297, 330, 363, 396, 429, 462, 495]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    76: 'assert candidate(nums=[5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 15, 14, 13, 12, 11, 20, 19, 18, 17, 16]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    77: 'assert candidate(nums=[21, 42, 63, 84, 105, 126]) == [0, 0, 0, 1, 1, 1]',
    78: 'assert candidate(nums=[37, 42, 19, 78, 55, 84, 21, 91, 60, 100, 101]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    79: 'assert candidate(nums=[82, 73, 64, 55, 46, 37, 28, 19, 10, 11, 20, 29, 38, 47, 56, 65, 74, 83, 92]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    81: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    83: 'assert candidate(nums=[999, 998, 997, 996, 995, 994, 993, 992, 991, 990]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    85: 'assert candidate(nums=[7, 14, 21, 28, 35, 42, 49, 56, 63, 70, 77, 84, 91, 98]) == [0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1]',
    86: 'assert candidate(nums=[999, 888, 777, 666, 555, 444, 333, 222, 111]) == [0, 0, 0, 0, 1, 1, 1, 1, 1]',
    87: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    88: 'assert candidate(nums=[13, 27, 42, 55, 68, 81, 94, 107, 120, 133]) == [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    90: 'assert candidate(nums=[999, 1000, 501, 502, 251, 252, 125, 126, 63, 64]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    91: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9]) == [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    92: 'assert candidate(nums=[77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    93: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]',
    94: 'assert candidate(nums=[9, 7, 5, 3, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1]',
    95: 'assert candidate(nums=[100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]',
    96: 'assert candidate(nums=[500, 499, 498, 497, 496, 495, 494, 493, 492, 491, 490, 489, 488, 487, 486, 485, 484, 483, 482, 481]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    97: 'assert candidate(nums=[123, 456, 789, 101, 202, 303, 404, 505, 606, 707]) == [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
    98: 'assert candidate(nums=[1, 3, 5, 7, 9, 2, 4, 6, 8, 10, 11, 13, 15, 17, 19, 12, 14, 16, 18, 20]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    99: 'assert candidate(nums=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991, 990, 989, 988, 987, 986]) == [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1]',
    100: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]',
    101: 'assert candidate(nums=[101, 202, 303, 404, 505, 606, 707, 808, 909]) == [0, 0, 0, 0, 1, 1, 1, 1, 1]',
    103: 'assert candidate(nums=[8, 15, 17, 22, 31, 46, 59, 68, 77, 84, 93]) == [0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
