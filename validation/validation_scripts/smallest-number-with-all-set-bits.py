"""
Validation for LeetCode problem: smallest-number-with-all-set-bits (question 3370, Easy)

Usage:
    python3 smallest-number-with-all-set-bits.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().smallestNumber'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 52 of the CSV's 56 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [8, 32, 38, 48]
TESTS = {
    0: 'assert candidate(n=3) == 3',
    1: 'assert candidate(n=12) == 15',
    2: 'assert candidate(n=100) == 127',
    3: 'assert candidate(n=1000) == 1023',
    4: 'assert candidate(n=5) == 7',
    5: 'assert candidate(n=64) == 127',
    6: 'assert candidate(n=16) == 31',
    7: 'assert candidate(n=2) == 3',
    9: 'assert candidate(n=8) == 15',
    10: 'assert candidate(n=255) == 255',
    11: 'assert candidate(n=999) == 1023',
    12: 'assert candidate(n=256) == 511',
    13: 'assert candidate(n=768) == 1023',
    14: 'assert candidate(n=14) == 15',
    15: 'assert candidate(n=512) == 1023',
    16: 'assert candidate(n=9) == 15',
    17: 'assert candidate(n=31) == 31',
    18: 'assert candidate(n=6) == 7',
    19: 'assert candidate(n=1) == 1',
    20: 'assert candidate(n=500) == 511',
    21: 'assert candidate(n=7) == 7',
    22: 'assert candidate(n=10) == 15',
    23: 'assert candidate(n=63) == 63',
    24: 'assert candidate(n=576) == 1023',
    25: 'assert candidate(n=639) == 1023',
    26: 'assert candidate(n=666) == 1023',
    27: 'assert candidate(n=678) == 1023',
    28: 'assert candidate(n=511) == 511',
    29: 'assert candidate(n=991) == 1023',
    30: 'assert candidate(n=890) == 1023',
    31: 'assert candidate(n=769) == 1023',
    33: 'assert candidate(n=448) == 511',
    34: 'assert candidate(n=123) == 127',
    35: 'assert candidate(n=384) == 511',
    36: 'assert candidate(n=345) == 511',
    37: 'assert candidate(n=257) == 511',
    39: 'assert candidate(n=640) == 1023',
    40: 'assert candidate(n=733) == 1023',
    41: 'assert candidate(n=128) == 255',
    42: 'assert candidate(n=101) == 127',
    43: 'assert candidate(n=777) == 1023',
    44: 'assert candidate(n=789) == 1023',
    45: 'assert candidate(n=555) == 1023',
    46: 'assert candidate(n=383) == 511',
    47: 'assert candidate(n=997) == 1023',
    49: 'assert candidate(n=127) == 127',
    50: 'assert candidate(n=800) == 1023',
    51: 'assert candidate(n=456) == 511',
    52: 'assert candidate(n=960) == 1023',
    53: 'assert candidate(n=767) == 1023',
    54: 'assert candidate(n=998) == 1023',
    55: 'assert candidate(n=719) == 1023',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
