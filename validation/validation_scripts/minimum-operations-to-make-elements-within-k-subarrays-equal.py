"""
Validation for LeetCode problem: minimum-operations-to-make-elements-within-k-subarrays-equal (question 3505, Hard)

Usage:
    python3 minimum-operations-to-make-elements-within-k-subarrays-equal.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minOperations'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 77 of the CSV's 80 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [21, 22, 27]
TESTS = {
    0: 'assert candidate(nums=[1000000, -1000000, 1000000, -1000000, 1000000], x=2, k=2) == 4000000',
    1: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=10, k=1) == 0',
    2: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=2, k=5) == 0',
    3: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], x=5, k=2) == 0',
    4: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=5, k=2) == 0',
    5: 'assert candidate(nums=[9, -2, -2, -2, 1, 5], x=2, k=2) == 3',
    6: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=5, k=4) == 0',
    7: 'assert candidate(nums=[1, 2, 1, 2, 1, 2, 1, 2, 1, 2], x=2, k=5) == 5',
    8: 'assert candidate(nums=[5, -2, 1, 3, 7, 3, 6, 4, -1], x=3, k=2) == 8',
    9: 'assert candidate(nums=[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1], x=4, k=2) == 0',
    10: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9], x=3, k=3) == 6',
    11: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], x=3, k=3) == 6',
    12: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=5, k=1) == 0',
    13: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], x=2, k=3) == 3',
    14: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], x=5, k=1) == 6',
    15: 'assert candidate(nums=[1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10], x=3, k=9) == 0',
    16: 'assert candidate(nums=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75], x=5, k=3) == 90',
    17: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500], x=5, k=3) == 1800',
    18: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], x=3, k=10) == 20',
    19: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150], x=5, k=3) == 180',
    20: 'assert candidate(nums=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], x=10, k=2) == 0',
    23: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], x=5, k=4) == 0',
    24: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25], x=5, k=2) == 24',
    25: 'assert candidate(nums=[-1, -1, -1, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5], x=3, k=4) == 0',
    26: 'assert candidate(nums=[-10, -20, -30, -40, -50, -60, -70, -80, -90, -100], x=5, k=2) == 120',
    28: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29], x=3, k=5) == 20',
    29: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130], x=4, k=3) == 120',
    30: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], x=5, k=3) == 36',
    31: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -7, -8, -9, -10], x=5, k=4) == 24',
    32: 'assert candidate(nums=[100, 50, 100, 50, 100, 50, 100, 50, 100, 50, 100, 50, 100, 50], x=3, k=4) == 200',
    33: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], x=5, k=5) == 30',
    34: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250], x=5, k=5) == 300',
    35: 'assert candidate(nums=[1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2, 1, 1, 2, 2], x=2, k=10) == 0',
    36: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=5, k=3) == 0',
    37: 'assert candidate(nums=[100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115], x=5, k=3) == 18',
    38: 'assert candidate(nums=[7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7], x=10, k=2) == 0',
    39: 'assert candidate(nums=[1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1], x=2, k=10) == 8',
    40: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5], x=5, k=4) == 0',
    41: 'assert candidate(nums=[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1], x=4, k=5) == 0',
    42: 'assert candidate(nums=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], x=5, k=10) == 0',
    43: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000], x=6, k=3) == 2700',
    44: 'assert candidate(nums=[10, 15, 10, 20, 25, 20, 30, 35, 30, 40, 45, 40, 50, 55, 50], x=3, k=5) == 25',
    45: 'assert candidate(nums=[1000000, -1000000, 1000000, -1000000, 1000000, -1000000, 1000000, -1000000], x=4, k=2) == 8000000',
    46: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=10, k=3) == 0',
    47: 'assert candidate(nums=[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26], x=5, k=4) == 24',
    48: 'assert candidate(nums=[10, 15, 10, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125], x=7, k=3) == 175',
    49: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], x=5, k=6) == 36',
    50: 'assert candidate(nums=[-1, -1, -1, -1, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 10, 10, 10, 10], x=4, k=5) == 0',
    51: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=10, k=2) == 0',
    52: 'assert candidate(nums=[5, 5, 5, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3], x=3, k=4) == 0',
    53: 'assert candidate(nums=[10, 15, 10, 15, 10, 15, 10, 15, 10, 15], x=5, k=2) == 20',
    54: 'assert candidate(nums=[10, 10, 10, 20, 20, 20, 30, 30, 30, 40, 40, 40, 50, 50, 50], x=3, k=5) == 0',
    55: 'assert candidate(nums=[1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4, 5, 4, 3, 2, 1, 2, 3, 4], x=4, k=3) == 6',
    56: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30], x=5, k=5) == 30',
    57: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150], x=5, k=3) == 180',
    58: 'assert candidate(nums=[1, 100, 2, 99, 3, 98, 4, 97, 5, 96, 6, 95, 7, 94, 8, 93, 9, 92, 10, 91, 11, 90, 12, 89], x=4, k=6) == 1056',
    59: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000], x=5, k=4) == 2400',
    60: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], x=5, k=4) == 24',
    61: 'assert candidate(nums=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25], x=5, k=5) == 30',
    62: 'assert candidate(nums=[-1, -1, -1, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9], x=3, k=10) == 0',
    63: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100], x=10, k=10) == 250',
    64: 'assert candidate(nums=[100, -100, 200, -200, 300, -300, 400, -400, 500, -500, 600, -600, 700, -700, 800, -800], x=4, k=4) == 7200',
    65: 'assert candidate(nums=[-50, -50, -50, -50, -50, 50, 50, 50, 50, 50, -50, -50, -50, -50, -50, 50, 50, 50, 50, 50], x=5, k=4) == 0',
    66: 'assert candidate(nums=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100, 100], x=10, k=2) == 0',
    67: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50], x=10, k=5) == 125',
    68: 'assert candidate(nums=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -11, -12, -13, -14, -15, -16, -17, -18, -19, -20], x=4, k=5) == 20',
    69: 'assert candidate(nums=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10], x=5, k=10) == 0',
    70: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50], x=7, k=5) == 60',
    71: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -11, -12, -13, -14, -15, -16, -17, -18, -19], x=5, k=5) == 30',
    72: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], x=3, k=8) == 0',
    73: 'assert candidate(nums=[1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10], x=4, k=5) == 10',
    74: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60], x=6, k=10) == 90',
    75: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -11, -12, -13, -14], x=4, k=5) == 20',
    76: 'assert candidate(nums=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19], x=4, k=5) == 20',
    77: 'assert candidate(nums=[1000000, -1000000, 0, 1000000, -1000000, 0, 1000000, -1000000, 0, 1000000, -1000000, 0], x=4, k=3) == 8000000',
    78: 'assert candidate(nums=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], x=10, k=2) == 0',
    79: 'assert candidate(nums=[-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5], x=5, k=2) == 12',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
