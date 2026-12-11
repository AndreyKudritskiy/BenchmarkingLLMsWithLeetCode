"""
Validation for LeetCode problem: fruits-into-baskets-ii (question 3477, Easy)

Usage:
    python3 fruits-into-baskets-ii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().numOfUnplacedFruits'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 100 of the CSV's 107 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [3, 35, 47, 60, 64, 72, 86]
TESTS = {
    0: 'assert candidate(fruits=[5, 5, 5, 5], baskets=[4, 4, 4, 4]) == 4',
    1: 'assert candidate(fruits=[100, 200, 300], baskets=[100, 200, 300]) == 0',
    2: 'assert candidate(fruits=[1, 3, 5, 7], baskets=[2, 4, 6, 8]) == 0',
    4: 'assert candidate(fruits=[10, 20, 30], baskets=[5, 15, 25]) == 1',
    5: 'assert candidate(fruits=[5, 5, 5], baskets=[5, 5, 5]) == 0',
    6: 'assert candidate(fruits=[10, 20, 30], baskets=[10, 20, 30]) == 0',
    7: 'assert candidate(fruits=[5, 5, 5, 5], baskets=[1, 1, 1, 1]) == 4',
    8: 'assert candidate(fruits=[100, 100], baskets=[50, 50]) == 2',
    9: 'assert candidate(fruits=[100, 200, 300], baskets=[50, 150, 250]) == 1',
    10: 'assert candidate(fruits=[3, 6, 1], baskets=[6, 4, 7]) == 0',
    11: 'assert candidate(fruits=[5, 5, 5], baskets=[4, 4, 4]) == 3',
    12: 'assert candidate(fruits=[1, 2, 3], baskets=[3, 2, 1]) == 1',
    13: 'assert candidate(fruits=[4, 2, 5], baskets=[3, 5, 4]) == 1',
    14: 'assert candidate(fruits=[5, 5, 5, 5], baskets=[5, 5, 5, 5]) == 0',
    15: 'assert candidate(fruits=[500, 500], baskets=[1000, 1000]) == 0',
    16: 'assert candidate(fruits=[1, 1, 1], baskets=[1, 1, 1]) == 0',
    17: 'assert candidate(fruits=[1, 1, 1, 1], baskets=[1, 1, 1, 1]) == 0',
    18: 'assert candidate(fruits=[1, 2, 3, 4], baskets=[4, 3, 2, 1]) == 2',
    19: 'assert candidate(fruits=[100, 200, 300, 400], baskets=[100, 150, 200, 250]) == 2',
    20: 'assert candidate(fruits=[1000], baskets=[1000]) == 0',
    21: 'assert candidate(fruits=[10, 10, 10], baskets=[1, 1, 1]) == 3',
    22: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == 1',
    23: 'assert candidate(fruits=[10, 5, 20, 25, 15], baskets=[20, 10, 30, 15, 25]) == 0',
    24: 'assert candidate(fruits=[50, 60, 70, 80], baskets=[40, 60, 75, 80]) == 1',
    25: 'assert candidate(fruits=[90, 80, 70, 60, 50], baskets=[50, 60, 70, 80, 90]) == 0',
    26: 'assert candidate(fruits=[300, 200, 100, 400, 500], baskets=[100, 200, 300, 400, 500]) == 0',
    27: 'assert candidate(fruits=[100, 150, 200, 250, 300], baskets=[90, 160, 190, 260, 310]) == 1',
    28: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    29: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60], baskets=[5, 15, 25, 35, 45, 55]) == 1',
    30: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 0',
    31: 'assert candidate(fruits=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 9',
    32: 'assert candidate(fruits=[500, 300, 100, 400, 200], baskets=[100, 200, 300, 400, 500]) == 0',
    33: 'assert candidate(fruits=[10, 20, 30, 40, 50], baskets=[50, 40, 30, 20, 10]) == 2',
    34: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    36: 'assert candidate(fruits=[123, 456, 789, 101, 202, 303, 404, 505, 606, 707], baskets=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 1',
    37: 'assert candidate(fruits=[50, 50, 50, 50, 50], baskets=[100, 100, 100, 100, 100]) == 0',
    38: 'assert candidate(fruits=[300, 200, 100, 50], baskets=[50, 100, 200, 300]) == 0',
    39: 'assert candidate(fruits=[5, 15, 25, 35, 45], baskets=[35, 45, 15, 25, 50]) == 1',
    40: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 5',
    41: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 0',
    42: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 5',
    43: 'assert candidate(fruits=[1, 2, 3, 4, 5], baskets=[5, 4, 3, 2, 1]) == 2',
    44: 'assert candidate(fruits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 5',
    45: 'assert candidate(fruits=[100, 200, 300, 400], baskets=[400, 300, 200, 100]) == 2',
    46: 'assert candidate(fruits=[8, 8, 8, 8, 8], baskets=[5, 5, 5, 5, 5]) == 5',
    48: 'assert candidate(fruits=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19], baskets=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 0',
    49: 'assert candidate(fruits=[1, 3, 2, 5, 4, 7, 6, 9, 8, 10], baskets=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 5',
    50: 'assert candidate(fruits=[10, 5, 15, 20], baskets=[5, 10, 15, 25]) == 0',
    51: 'assert candidate(fruits=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20], baskets=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == 1',
    52: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == 0',
    53: 'assert candidate(fruits=[1000, 500, 250, 125, 62], baskets=[1000, 500, 250, 125, 62]) == 0',
    54: 'assert candidate(fruits=[5, 5, 5, 5, 5], baskets=[1, 1, 1, 1, 1]) == 5',
    55: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 5',
    56: 'assert candidate(fruits=[100, 50, 200, 300, 150, 100, 250, 50, 200, 350], baskets=[50, 100, 150, 200, 250, 300, 350, 400, 450, 500]) == 0',
    57: 'assert candidate(fruits=[10, 10, 10, 10, 10], baskets=[5, 5, 5, 5, 5]) == 5',
    58: 'assert candidate(fruits=[9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == 0',
    59: 'assert candidate(fruits=[25, 25, 25, 25], baskets=[20, 30, 30, 40]) == 1',
    61: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[500, 400, 300, 200, 100]) == 2',
    62: 'assert candidate(fruits=[90, 80, 70, 60, 50, 40, 30, 20, 10], baskets=[10, 20, 30, 40, 50, 60, 70, 80, 90]) == 0',
    63: 'assert candidate(fruits=[50, 50, 50, 50, 50], baskets=[40, 40, 40, 40, 40]) == 5',
    65: 'assert candidate(fruits=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], baskets=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 0',
    66: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[250, 150, 350, 550, 450]) == 1',
    67: 'assert candidate(fruits=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], baskets=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 0',
    68: 'assert candidate(fruits=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100], baskets=[100, 50, 100, 50, 100, 50, 100, 50, 100, 50]) == 5',
    69: 'assert candidate(fruits=[50, 30, 20, 40, 60], baskets=[30, 50, 60, 40, 20]) == 1',
    70: 'assert candidate(fruits=[50, 60, 70, 80], baskets=[40, 50, 60, 70]) == 1',
    71: 'assert candidate(fruits=[1000, 999, 998, 997, 996, 995, 994, 993, 992, 991], baskets=[1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000, 1000]) == 0',
    73: 'assert candidate(fruits=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], baskets=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 0',
    74: 'assert candidate(fruits=[5, 10, 15, 20], baskets=[25, 10, 5, 30]) == 1',
    75: 'assert candidate(fruits=[1, 2, 3, 4, 5], baskets=[5, 4, 3, 2, 1]) == 2',
    76: 'assert candidate(fruits=[999, 998, 997, 996, 995], baskets=[1000, 1000, 1000, 1000, 1000]) == 0',
    77: 'assert candidate(fruits=[150, 250, 350, 50, 100], baskets=[100, 200, 300, 400, 500]) == 0',
    78: 'assert candidate(fruits=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100], baskets=[90, 90, 90, 90, 90, 90, 90, 90, 90, 90]) == 10',
    79: 'assert candidate(fruits=[50, 50, 50, 50, 50, 50, 50, 50, 50, 50], baskets=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 0',
    80: 'assert candidate(fruits=[1, 10, 100, 1000], baskets=[1000, 100, 10, 1]) == 2',
    81: 'assert candidate(fruits=[10, 10, 10, 10, 10], baskets=[2, 2, 2, 2, 2]) == 5',
    82: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[150, 250, 350, 450, 550]) == 0',
    83: 'assert candidate(fruits=[100, 200, 300, 400], baskets=[150, 250, 350, 450]) == 0',
    84: 'assert candidate(fruits=[900, 800, 700, 600, 500, 400, 300, 200, 100, 1], baskets=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 0',
    85: 'assert candidate(fruits=[1, 1, 1, 1], baskets=[1, 1, 1, 1]) == 0',
    87: 'assert candidate(fruits=[500, 400, 300, 200, 100], baskets=[100, 200, 300, 400, 500]) == 0',
    88: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[50, 150, 250, 350, 450]) == 1',
    89: 'assert candidate(fruits=[1, 3, 5, 7, 9], baskets=[2, 4, 6, 8, 10]) == 0',
    90: 'assert candidate(fruits=[200, 100, 50, 250, 150], baskets=[150, 250, 200, 100, 50]) == 2',
    91: 'assert candidate(fruits=[100, 200, 300, 400, 500], baskets=[150, 250, 350, 450, 550]) == 0',
    92: 'assert candidate(fruits=[5, 10, 15, 20, 25], baskets=[25, 20, 15, 10, 5]) == 2',
    93: 'assert candidate(fruits=[1, 2, 3, 4, 5], baskets=[1, 1, 1, 1, 1]) == 4',
    94: 'assert candidate(fruits=[100, 100, 100, 100, 100], baskets=[1, 1, 1, 1, 1]) == 5',
    95: 'assert candidate(fruits=[5, 10, 15, 20, 25, 30, 35, 40, 45, 50], baskets=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 0',
    96: 'assert candidate(fruits=[9, 8, 7, 6, 5, 4, 3, 2, 1], baskets=[1, 2, 3, 4, 5, 6, 7, 8, 9]) == 0',
    97: 'assert candidate(fruits=[20, 50, 30, 10, 40], baskets=[10, 40, 50, 20, 30]) == 1',
    98: 'assert candidate(fruits=[200, 300, 400], baskets=[400, 300, 200]) == 1',
    99: 'assert candidate(fruits=[500, 300, 200, 100, 50], baskets=[400, 350, 250, 150, 100]) == 1',
    100: 'assert candidate(fruits=[50, 50, 50, 50, 50, 50, 50, 50, 50, 50], baskets=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100]) == 0',
    101: 'assert candidate(fruits=[1, 2, 3, 4, 5], baskets=[5, 5, 5, 5, 5]) == 0',
    102: 'assert candidate(fruits=[100, 100, 100, 100], baskets=[50, 50, 50, 50]) == 4',
    103: 'assert candidate(fruits=[2, 4, 6, 8, 10], baskets=[10, 8, 6, 4, 2]) == 2',
    104: 'assert candidate(fruits=[100, 50, 200, 300], baskets=[150, 100, 250, 300]) == 0',
    105: 'assert candidate(fruits=[90, 50, 60, 70], baskets=[60, 70, 80, 90]) == 0',
    106: 'assert candidate(fruits=[500, 300, 200, 100, 50], baskets=[400, 600, 200, 300, 100]) == 0',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
