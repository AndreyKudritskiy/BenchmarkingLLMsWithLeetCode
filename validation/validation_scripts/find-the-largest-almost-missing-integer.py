"""
Validation for LeetCode problem: find-the-largest-almost-missing-integer (question 3471, Easy)

Usage:
    python3 find-the-largest-almost-missing-integer.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().largestInteger'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 105 of the CSV's 120 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [31, 38, 39, 47, 50, 51, 73, 77, 78, 80, 89, 91, 92, 97, 112]
TESTS = {
    0: 'assert candidate(nums=[2, 2, 3, 3, 4, 4, 5, 5], k=2) == -1',
    1: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=10) == 10',
    2: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=5) == 10',
    3: 'assert candidate(nums=[1, 2, 3, 4, 5], k=2) == 5',
    4: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=3) == -1',
    5: 'assert candidate(nums=[1, 2, 2, 3, 3, 3, 4, 4, 4, 4], k=4) == 1',
    6: 'assert candidate(nums=[10, 20, 30, 40, 50], k=5) == 50',
    7: 'assert candidate(nums=[5, 5, 5, 5, 5], k=3) == -1',
    8: 'assert candidate(nums=[10, 20, 30, 40, 50], k=2) == 50',
    9: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], k=4) == 19',
    10: 'assert candidate(nums=[1, 3, 1, 3, 1, 3], k=3) == -1',
    11: 'assert candidate(nums=[42, 42, 42, 42, 42, 42, 42], k=7) == 42',
    12: 'assert candidate(nums=[1, 2, 3, 2, 1, 2, 3, 2, 1], k=3) == -1',
    13: 'assert candidate(nums=[42], k=1) == 42',
    14: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], k=1) == 19',
    15: 'assert candidate(nums=[1, 1, 1, 1, 1], k=1) == -1',
    16: 'assert candidate(nums=[3, 9, 7, 2, 1, 7], k=4) == 3',
    17: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], k=10) == 19',
    18: 'assert candidate(nums=[3, 9, 2, 1, 7], k=3) == 7',
    19: 'assert candidate(nums=[1, 1, 2, 2, 3, 3], k=2) == -1',
    20: 'assert candidate(nums=[0, 0], k=1) == -1',
    21: 'assert candidate(nums=[1, 2, 3, 4, 5], k=1) == 5',
    22: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], k=2) == -1',
    23: 'assert candidate(nums=[5, 4, 3, 2, 1], k=3) == 5',
    24: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=10) == -1',
    25: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], k=4) == 15',
    26: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=4) == -1',
    27: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=7) == 20',
    28: 'assert candidate(nums=[4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], k=10) == 25',
    29: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=19) == 20',
    30: 'assert candidate(nums=[7, 6, 5, 7, 5, 6, 7, 6, 5, 7, 5, 6, 7], k=7) == -1',
    32: 'assert candidate(nums=[15, 25, 15, 30, 25, 30, 15, 25, 30, 15, 25, 30], k=5) == -1',
    33: 'assert candidate(nums=[10, 10, 10, 20, 20, 20, 30, 30, 30], k=2) == -1',
    34: 'assert candidate(nums=[7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10], k=3) == -1',
    35: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], k=15) == -1',
    36: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], k=5) == 12',
    37: 'assert candidate(nums=[8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 10, 10, 10, 10, 10], k=5) == -1',
    40: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3], k=20) == -1',
    41: 'assert candidate(nums=[5, 3, 9, 3, 5, 9, 5, 3, 9], k=3) == -1',
    42: 'assert candidate(nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3], k=3) == -1',
    43: 'assert candidate(nums=[5, 5, 5, 5, 5, 5], k=3) == -1',
    44: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], k=6) == 12',
    45: 'assert candidate(nums=[10, 20, 30, 40, 50, 10, 20, 30, 40, 50], k=5) == -1',
    46: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=4) == 10',
    48: 'assert candidate(nums=[42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42], k=21) == 42',
    49: 'assert candidate(nums=[15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 15',
    52: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 1, 2, 3, 4, 5], k=15) == -1',
    53: 'assert candidate(nums=[1, 2, 2, 1, 3, 3, 1, 2, 1, 2, 3], k=3) == -1',
    54: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], k=5) == 15',
    55: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9], k=4) == -1',
    56: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], k=4) == -1',
    57: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=3) == -1',
    58: 'assert candidate(nums=[5, 4, 3, 2, 1, 5, 4, 3, 2, 1], k=5) == -1',
    59: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15], k=15) == -1',
    60: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], k=7) == 15',
    61: 'assert candidate(nums=[5, 2, 5, 3, 5, 2, 5, 3, 5, 2, 5], k=3) == -1',
    62: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], k=20) == 7',
    63: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=5) == 20',
    64: 'assert candidate(nums=[42, 24, 42, 24, 42, 24, 42, 24], k=5) == -1',
    65: 'assert candidate(nums=[8, 6, 4, 2, 0, 2, 4, 6, 8, 10, 12, 14], k=5) == 14',
    66: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4, 3, 3, 8, 3, 2, 7, 9, 5], k=10) == -1',
    67: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], k=3) == -1',
    68: 'assert candidate(nums=[1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9], k=4) == 1',
    69: 'assert candidate(nums=[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 1, 2, 3, 4, 5, 6], k=7) == 7',
    70: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4], k=3) == -1',
    71: 'assert candidate(nums=[10, 20, 10, 30, 10, 20, 30, 10, 20, 30, 10, 20, 30], k=5) == -1',
    72: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9], k=5) == -1',
    74: 'assert candidate(nums=[8, 6, 4, 2, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], k=3) == 31',
    75: 'assert candidate(nums=[5, 3, 5, 2, 5, 3, 5], k=3) == -1',
    76: 'assert candidate(nums=[1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5], k=3) == 5',
    79: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7], k=2) == -1',
    81: 'assert candidate(nums=[29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0], k=10) == 29',
    82: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=4) == 10',
    83: 'assert candidate(nums=[5, 4, 3, 2, 1, 5, 4, 3, 2, 1], k=5) == -1',
    84: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], k=2) == -1',
    85: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31], k=4) == 31',
    86: 'assert candidate(nums=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], k=15) == 30',
    87: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=5) == -1',
    88: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=2) == 20',
    90: 'assert candidate(nums=[50, 49, 48, 47, 46, 45, 44, 43, 42, 41, 40, 39, 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=25) == 50',
    93: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50], k=50) == 50',
    94: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8], k=9) == -1',
    95: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=6) == 10',
    96: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], k=5) == 10',
    98: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], k=12) == 25',
    99: 'assert candidate(nums=[42, 42, 42, 42, 42, 42, 41, 41, 41, 41, 40, 40, 40, 39, 39], k=3) == -1',
    100: 'assert candidate(nums=[45, 45, 45, 45, 45, 45, 45], k=3) == -1',
    101: 'assert candidate(nums=[5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 5, 4, 3, 2, 1], k=6) == -1',
    102: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=20) == 20',
    103: 'assert candidate(nums=[2, 3, 5, 7, 11, 13, 17, 19, 23, 29], k=5) == 29',
    104: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=10) == 20',
    105: 'assert candidate(nums=[5, 8, 5, 9, 8, 9, 10, 8, 10, 9], k=4) == -1',
    106: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], k=10) == 20',
    107: 'assert candidate(nums=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1], k=5) == 20',
    108: 'assert candidate(nums=[42, 42, 42, 42, 42, 42, 42, 42, 42, 42], k=10) == 42',
    109: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2, 1, 2], k=10) == -1',
    110: 'assert candidate(nums=[1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], k=2) == 1',
    111: 'assert candidate(nums=[10, 10, 20, 20, 30, 30, 40, 40, 50, 50], k=3) == -1',
    113: 'assert candidate(nums=[15, 20, 15, 20, 15, 20, 15, 20, 15, 20], k=4) == -1',
    114: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4, 3], k=7) == -1',
    115: 'assert candidate(nums=[3, 6, 3, 9, 6, 9, 12, 6, 12, 9, 12, 9, 3, 6, 9, 3, 6, 9], k=6) == -1',
    116: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 19, 20, 20], k=5) == -1',
    117: 'assert candidate(nums=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], k=6) == 20',
    118: 'assert candidate(nums=[7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10, 11, 11, 11], k=3) == -1',
    119: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], k=10) == -1',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
