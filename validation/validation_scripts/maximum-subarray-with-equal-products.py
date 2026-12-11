"""
Validation for LeetCode problem: maximum-subarray-with-equal-products (question 3411, Easy)

Usage:
    python3 maximum-subarray-with-equal-products.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxLength'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 47 of the CSV's 126 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [0, 4, 6, 10, 11, 19, 21, 22, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 43, 44, 46, 48, 49, 50, 51, 52, 53, 54, 56, 58, 61, 62, 64, 65, 66, 67, 69, 70, 72, 73, 77, 78, 79, 80, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 94, 95, 99, 101, 102, 103, 104, 105, 107, 108, 110, 111, 112, 113, 114, 118, 119, 120, 122, 124, 125]
TESTS = {
    1: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5]) == 2',
    2: 'assert candidate(nums=[6, 3, 2, 1, 5, 4]) == 4',
    3: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 3',
    5: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 3',
    7: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7]) == 2',
    8: 'assert candidate(nums=[2, 3, 4, 5, 6]) == 3',
    9: 'assert candidate(nums=[10, 5, 2, 1, 10, 5, 2]) == 3',
    12: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1]) == 7',
    13: 'assert candidate(nums=[7, 1, 1, 1, 7]) == 4',
    14: 'assert candidate(nums=[1, 2, 3, 1, 4, 5, 1]) == 5',
    15: 'assert candidate(nums=[1, 2, 1, 2, 1, 1, 1]) == 5',
    16: 'assert candidate(nums=[10, 5, 1, 2, 4]) == 3',
    17: 'assert candidate(nums=[2, 2, 2, 2, 2, 2]) == 2',
    18: 'assert candidate(nums=[1, 1, 1, 1, 1]) == 5',
    20: 'assert candidate(nums=[1, 3, 2, 4, 5, 6, 7, 8, 9, 10]) == 3',
    23: 'assert candidate(nums=[3, 3, 3, 3, 3, 3, 3]) == 2',
    24: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 2',
    25: 'assert candidate(nums=[3, 3, 3, 3, 3]) == 2',
    26: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5]) == 2',
    27: 'assert candidate(nums=[2, 2, 2, 2, 2]) == 2',
    28: 'assert candidate(nums=[2, 2, 2, 2, 2, 2, 2]) == 2',
    42: 'assert candidate(nums=[1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5]) == 5',
    45: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]) == 2',
    47: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5]) == 3',
    55: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 15',
    57: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10]) == 3',
    59: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5]) == 3',
    60: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10]) == 3',
    63: 'assert candidate(nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2]) == 4',
    68: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]) == 3',
    71: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3]) == 7',
    74: 'assert candidate(nums=[1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 5]) == 2',
    75: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 3',
    76: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 3',
    81: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 3',
    93: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6]) == 4',
    96: 'assert candidate(nums=[1, 3, 2, 6, 3, 2, 1, 5, 10, 5]) == 4',
    97: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5]) == 4',
    98: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 2',
    100: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 10',
    106: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 3',
    109: 'assert candidate(nums=[3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2]) == 7',
    115: 'assert candidate(nums=[1, 1, 2, 3, 2, 3, 4, 5, 4, 5, 6, 7, 6, 7, 8]) == 4',
    116: 'assert candidate(nums=[1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5]) == 4',
    117: 'assert candidate(nums=[1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]) == 4',
    121: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 2, 2, 2, 2, 2]) == 2',
    123: 'assert candidate(nums=[2, 4, 6, 8, 10, 2, 4, 6, 8, 10, 2, 4, 6, 8, 10, 2, 4, 6, 8, 10]) == 2',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
