"""
Validation for LeetCode problem: smallest-number-with-all-set-bits (question 3370, Easy)

Usage:
    python3 smallest-number-with-all-set-bits.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from harness import run_validation

ENTRY_POINT = 'Solution().smallestNumber'

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"

# 56 test cases, one assert each (from the CSV "test" column)
TESTS = [
    'assert candidate(n=3) == 3',
    'assert candidate(n=12) == 15',
    'assert candidate(n=100) == 127',
    'assert candidate(n=1000) == 1023',
    'assert candidate(n=5) == 7',
    'assert candidate(n=64) == 127',
    'assert candidate(n=16) == 31',
    'assert candidate(n=2) == 3',
    'assert candidate(n=1024) == 2047',
    'assert candidate(n=8) == 15',
    'assert candidate(n=255) == 255',
    'assert candidate(n=999) == 1023',
    'assert candidate(n=256) == 511',
    'assert candidate(n=768) == 1023',
    'assert candidate(n=14) == 15',
    'assert candidate(n=512) == 1023',
    'assert candidate(n=9) == 15',
    'assert candidate(n=31) == 31',
    'assert candidate(n=6) == 7',
    'assert candidate(n=1) == 1',
    'assert candidate(n=500) == 511',
    'assert candidate(n=7) == 7',
    'assert candidate(n=10) == 15',
    'assert candidate(n=63) == 63',
    'assert candidate(n=576) == 1023',
    'assert candidate(n=639) == 1023',
    'assert candidate(n=666) == 1023',
    'assert candidate(n=678) == 1023',
    'assert candidate(n=511) == 511',
    'assert candidate(n=991) == 1023',
    'assert candidate(n=890) == 1023',
    'assert candidate(n=769) == 1023',
    'assert candidate(n=2047) == 2047',
    'assert candidate(n=448) == 511',
    'assert candidate(n=123) == 127',
    'assert candidate(n=384) == 511',
    'assert candidate(n=345) == 511',
    'assert candidate(n=257) == 511',
    'assert candidate(n=1001) == 1023',
    'assert candidate(n=640) == 1023',
    'assert candidate(n=733) == 1023',
    'assert candidate(n=128) == 255',
    'assert candidate(n=101) == 127',
    'assert candidate(n=777) == 1023',
    'assert candidate(n=789) == 1023',
    'assert candidate(n=555) == 1023',
    'assert candidate(n=383) == 511',
    'assert candidate(n=997) == 1023',
    'assert candidate(n=1023) == 1023',
    'assert candidate(n=127) == 127',
    'assert candidate(n=800) == 1023',
    'assert candidate(n=456) == 511',
    'assert candidate(n=960) == 1023',
    'assert candidate(n=767) == 1023',
    'assert candidate(n=998) == 1023',
    'assert candidate(n=719) == 1023',
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
