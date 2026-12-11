"""
Validation for LeetCode problem: count-partitions-with-even-sum-difference (question 3432, Easy)

Usage:
    python3 count-partitions-with-even-sum-difference.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().countPartitions'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 77 of the CSV's 92 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [11, 13, 14, 15, 16, 24, 30, 39, 43, 51, 70, 75, 81, 86, 90]
TESTS = {
    0: 'assert candidate(nums=[100, 100, 100, 100]) == 3',
    1: 'assert candidate(nums=[100, 100]) == 1',
    2: 'assert candidate(nums=[100, 100, 100, 100, 100]) == 4',
    3: 'assert candidate(nums=[1, 2, 2]) == 0',
    4: 'assert candidate(nums=[1, 1, 1, 1]) == 3',
    5: 'assert candidate(nums=[10, 10, 3, 7, 6]) == 4',
    6: 'assert candidate(nums=[2, 3, 5, 7, 11]) == 4',
    7: 'assert candidate(nums=[5, 5, 5, 5, 5]) == 0',
    8: 'assert candidate(nums=[1, 2, 3, 4, 5]) == 0',
    9: 'assert candidate(nums=[1, 3, 5, 7, 9]) == 0',
    10: 'assert candidate(nums=[2, 4, 6, 8]) == 3',
    12: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]) == 0',
    17: 'assert candidate(nums=[10, 20, 30, 40, 50, 60]) == 5',
    18: 'assert candidate(nums=[42, 24, 36, 18, 72, 36, 24, 42, 18, 72, 36, 24, 42, 18, 72, 36, 24, 42, 18, 72]) == 19',
    19: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2]) == 19',
    20: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]) == 99',
    21: 'assert candidate(nums=[50, 25, 75, 100, 60, 30, 40, 80, 90, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60]) == 0',
    22: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30]) == 14',
    23: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 19',
    25: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29]) == 0',
    26: 'assert candidate(nums=[99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99, 99]) == 0',
    27: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89, 88, 87, 86, 85, 84, 83, 82, 81]) == 19',
    28: 'assert candidate(nums=[1, 2, 4, 8, 16, 32, 64]) == 0',
    29: 'assert candidate(nums=[50, 40, 30, 20, 10, 10, 20, 30, 40, 50]) == 9',
    31: 'assert candidate(nums=[42, 24, 12, 6, 3, 1, 1, 3, 6, 12, 24, 42]) == 11',
    32: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 14',
    33: 'assert candidate(nums=[50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70]) == 20',
    34: 'assert candidate(nums=[100, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    35: 'assert candidate(nums=[99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99, 1, 99]) == 0',
    36: 'assert candidate(nums=[100, 50, 25, 12, 6, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 0',
    37: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 29',
    38: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10]) == 19',
    40: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]) == 14',
    41: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5]) == 9',
    42: 'assert candidate(nums=[50, 49, 48, 47, 46, 45, 44, 43, 42, 41, 40, 39, 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 0',
    44: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90]) == 0',
    45: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2]) == 87',
    46: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71]) == 0',
    47: 'assert candidate(nums=[100, 99, 98, 97, 96, 95, 94, 93, 92, 91]) == 0',
    48: 'assert candidate(nums=[7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]) == 21',
    49: 'assert candidate(nums=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == 9',
    50: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]) == 19',
    52: 'assert candidate(nums=[99, 100, 99, 100, 99, 100, 99]) == 6',
    53: 'assert candidate(nums=[10, 20, 30, 40, 50, 60]) == 5',
    54: 'assert candidate(nums=[25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25]) == 19',
    55: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5]) == 7',
    56: 'assert candidate(nums=[97, 89, 83, 79, 73, 71, 67, 61, 59, 53, 47, 43, 41, 37, 31, 29, 23, 19, 17, 13, 11, 7, 5, 3, 2]) == 24',
    57: 'assert candidate(nums=[2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 12, 12, 14, 14, 16, 16, 18, 18, 20, 20]) == 19',
    58: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 19',
    59: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2]) == 0',
    60: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]) == 0',
    61: 'assert candidate(nums=[3, 6, 9, 12, 15, 18, 21, 24, 27, 30, 33, 36, 39, 42, 45]) == 14',
    62: 'assert candidate(nums=[2, 4, 6, 8, 10, 12]) == 5',
    63: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 14',
    64: 'assert candidate(nums=[10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]) == 15',
    65: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 72',
    66: 'assert candidate(nums=[97, 98, 99, 100, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96]) == 99',
    67: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]) == 19',
    68: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 9',
    69: 'assert candidate(nums=[1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14]) == 14',
    71: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 19',
    72: 'assert candidate(nums=[100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1]) == 31',
    73: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5]) == 0',
    74: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 9',
    76: 'assert candidate(nums=[10, 15, 20, 25, 30, 35]) == 0',
    77: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70]) == 6',
    78: 'assert candidate(nums=[97, 89, 73, 61, 53, 47, 43, 41, 37, 31, 29, 23, 19, 17, 13, 11, 7, 5, 3, 2]) == 0',
    79: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39]) == 19',
    80: 'assert candidate(nums=[100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1, 100, 1]) == 19',
    82: 'assert candidate(nums=[97, 98, 99, 100, 97, 98, 99, 100, 97, 98, 99, 100, 97, 98, 99, 100, 97, 98, 99, 100]) == 19',
    83: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 9',
    84: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 9',
    85: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 19',
    87: 'assert candidate(nums=[15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15]) == 0',
    88: 'assert candidate(nums=[50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50]) == 19',
    89: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55]) == 10',
    91: 'assert candidate(nums=[7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]) == 0',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
