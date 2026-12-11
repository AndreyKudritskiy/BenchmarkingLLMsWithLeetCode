"""
Validation for LeetCode problem: maximum-coin-collection (question 3466, Medium)

Usage:
    python3 maximum-coin-collection.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxCoins'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 91 of the CSV's 94 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [60, 67, 76]
TESTS = {
    0: 'assert candidate(lane1=[-1, 1, -1, 1, -1], lane2=[1, -1, 1, -1, 1]) == 3',
    1: 'assert candidate(lane1=[1, 2, 3, 4, 5], lane2=[5, 4, 3, 2, 1]) == 21',
    2: 'assert candidate(lane1=[5], lane2=[-5]) == 5',
    3: 'assert candidate(lane1=[1, -1, -1, -1], lane2=[0, 3, 4, -5]) == 8',
    4: 'assert candidate(lane1=[1, -2, -10, 3], lane2=[-5, 10, 0, 1]) == 14',
    5: 'assert candidate(lane1=[-5, -4, -3], lane2=[-1, 2, 3]) == 5',
    6: 'assert candidate(lane1=[-3, -3, -3], lane2=[9, -2, 4]) == 11',
    7: 'assert candidate(lane1=[1000000000, -1000000000, 1000000000], lane2=[-1000000000, 1000000000, -1000000000]) == 3000000000',
    8: 'assert candidate(lane1=[-10], lane2=[-2]) == -2',
    9: 'assert candidate(lane1=[0, 0, 0, 0, 0], lane2=[0, 0, 0, 0, 0]) == 0',
    10: 'assert candidate(lane1=[1, -2, 3, -4, 5, -6, 7, -8, 9, -10], lane2=[-10, 9, -8, 7, -6, 5, -4, 3, -2, 1]) == 19',
    11: 'assert candidate(lane1=[100, 200, 300, 400, 500], lane2=[-100, -200, -300, -400, -500]) == 1500',
    12: 'assert candidate(lane1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], lane2=[20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 310',
    13: 'assert candidate(lane1=[-1, -2, -3, -4, -5], lane2=[5, 4, 3, 2, 1]) == 15',
    14: 'assert candidate(lane1=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], lane2=[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1]) == 10',
    15: 'assert candidate(lane1=[1, 2, 3, 4, 5, -6, -7, -8, -9, 10], lane2=[-1, -2, -3, -4, -5, 6, 7, 8, 9, 1]) == 55',
    16: 'assert candidate(lane1=[-10, -20, -30, -40, -50, -60, -70, -80, -90, -100], lane2=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 550',
    17: 'assert candidate(lane1=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10], lane2=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 550',
    18: 'assert candidate(lane1=[1, 1, 1, 1, 1, -1, -1, -1, -1, -1, 1, 1, 1, 1, 1], lane2=[-1, -1, -1, -1, -1, 1, 1, 1, 1, 1, -1, -1, -1, -1, -1]) == 15',
    19: 'assert candidate(lane1=[100, -200, 300, -400, 500, -600, 700, -800, 900, -1000], lane2=[-100, 200, -300, 400, -500, 600, -700, 800, -900, 1000]) == 2400',
    20: 'assert candidate(lane1=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], lane2=[-10, -20, -30, -40, -50, -60, -70, -80, -90, -100]) == 550',
    21: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30, 40, -40, 50, -50, 60, -60, 70, -70, 80, -80, 90, -90, 100, -100], lane2=[-100, 90, -80, 70, -60, 50, -40, 30, -20, 10, -10, 20, -30, 40, -50, 60, -70, 80, -90, 100]) == 270',
    22: 'assert candidate(lane1=[10, 20, 30, 40, 50], lane2=[-10, -20, -30, -40, -50]) == 150',
    23: 'assert candidate(lane1=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], lane2=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]) == 550',
    24: 'assert candidate(lane1=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10], lane2=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 55',
    25: 'assert candidate(lane1=[1, 2, 3, 4, 5, -10, 1, 2, 3, 4, 5], lane2=[-1, -2, -3, -4, -5, 10, -1, -2, -3, -4, -5]) == 40',
    26: 'assert candidate(lane1=[-1000000000, 0, 1000000000, 0, -1000000000, 0, 1000000000, 0, -1000000000, 0], lane2=[0, 1000000000, 0, -1000000000, 0, 1000000000, 0, -1000000000, 0, 1000000000]) == 3000000000',
    27: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30, 40, -40, 50], lane2=[-10, 10, -20, 20, -30, 30, -40, 40, -50]) == 130',
    28: 'assert candidate(lane1=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1], lane2=[-1, 1, -1, 1, -1, 1, -1, 1, -1, 1]) == 3',
    29: 'assert candidate(lane1=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200], lane2=[200, 190, 180, 170, 160, 150, 140, 130, 120, 110, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 3100',
    30: 'assert candidate(lane1=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100], lane2=[100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 800',
    31: 'assert candidate(lane1=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0], lane2=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0',
    32: 'assert candidate(lane1=[-5, 10, -15, 20, -25, 30, -35, 40, -45, 50], lane2=[5, -10, 15, -20, 25, -30, 35, -40, 45, -50]) == 135',
    33: 'assert candidate(lane1=[1, -2, 3, -4, 5, -6, 7, -8, 9, -10], lane2=[-1, 2, -3, 4, -5, 6, -7, 8, -9, 10]) == 24',
    34: 'assert candidate(lane1=[0, -1, 2, -3, 4, -5, 6, -7, 8, -9, 10], lane2=[10, -9, 8, -7, 6, -5, 4, -3, 2, -1, 0]) == 17',
    35: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30, 40, -40, 50, -50], lane2=[-50, 50, -40, 40, -30, 30, -20, 20, -10, 10]) == 110',
    36: 'assert candidate(lane1=[0, 0, 0, 0, 0], lane2=[1, 1, 1, 1, 1]) == 5',
    37: 'assert candidate(lane1=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150], lane2=[-150, 140, -130, 120, -110, 100, -90, 80, -70, 60, -50, 40, -30, 20, -10]) == 1320',
    38: 'assert candidate(lane1=[-1, 1, -1, 1, -1, 1, -1, 1, -1, 1], lane2=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1]) == 3',
    39: 'assert candidate(lane1=[999999999, -999999999, 999999999, -999999999, 999999999, -999999999, 999999999, -999999999, 999999999, -999999999], lane2=[-999999999, 999999999, -999999999, 999999999, -999999999, 999999999, -999999999, 999999999, -999999999, 999999999]) == 2999999997',
    40: 'assert candidate(lane1=[-1, 2, -3, 4, -5, 6, -7, 8, -9, 10], lane2=[10, -9, 8, -7, 6, -5, 4, -3, 2, -1]) == 20',
    41: 'assert candidate(lane1=[-1, 2, -3, 4, -5, 6, -7, 8], lane2=[8, -7, 6, -5, 4, -3, 2, -1]) == 16',
    42: 'assert candidate(lane1=[-10, 20, -30, 40, -50, 60, -70, 80, -90, 100], lane2=[10, -20, 30, -40, 50, -60, 70, -80, 90, -100]) == 270',
    43: 'assert candidate(lane1=[100000000, -200000000, 300000000, -400000000, 500000000], lane2=[500000000, -400000000, 300000000, -200000000, 100000000]) == 700000000',
    44: 'assert candidate(lane1=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], lane2=[-10, 10, -10, 10, -10, 10, -10, 10, -10, 10]) == 100',
    45: 'assert candidate(lane1=[100000000, -100000000, 200000000, -200000000, 300000000, -300000000], lane2=[-300000000, 300000000, -200000000, 200000000, -100000000, 100000000]) == 700000000',
    46: 'assert candidate(lane1=[100, 100, 100, 100, 100, 100, 100, 100, 100, 100], lane2=[100, 100, -200, -200, 100, 100, 100, 100, 100, 100]) == 1000',
    47: 'assert candidate(lane1=[1, 2, 3, 4, 5], lane2=[-5, -4, -3, -2, -1]) == 15',
    48: 'assert candidate(lane1=[10, 20, -30, 40, -50, 60, -70, 80, -90, 100], lane2=[-10, 15, -20, 25, -30, 35, -40, 45, -50, 55]) == 130',
    49: 'assert candidate(lane1=[100, -100, 100, -100, 100, -100, 100, -100, 100, -100], lane2=[-100, 100, -100, 100, -100, 100, -100, 100, -100, 100]) == 300',
    50: 'assert candidate(lane1=[0, 0, 0, 0, 0, 0], lane2=[1, 1, 1, 1, 1, 1]) == 6',
    51: 'assert candidate(lane1=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], lane2=[-10, -10, -10, -10, -10, -10, -10, -10, -10, -10]) == 100',
    52: 'assert candidate(lane1=[1, -1, 2, -2, 3, -3, 4, -4], lane2=[-4, 4, -3, 3, -2, 2, -1, 1]) == 9',
    53: 'assert candidate(lane1=[100, -50, 200, -300, 400], lane2=[-100, 50, -200, 300, -400]) == 950',
    54: 'assert candidate(lane1=[1, 2, 3, -6, 5, 4], lane2=[-1, -2, -3, 7, -5, -4]) == 22',
    55: 'assert candidate(lane1=[-10, -10, -10, -10, -10, -10, -10, -10, -10, -10], lane2=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]) == 100',
    56: 'assert candidate(lane1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], lane2=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 80',
    57: 'assert candidate(lane1=[10, 20, -30, 40, 50, -60, 70, -80, 90], lane2=[90, -80, 70, -60, 50, 40, -30, 20, 10]) == 210',
    58: 'assert candidate(lane1=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], lane2=[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]) == 20',
    59: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30, 40, -40, 50, -50], lane2=[-10, 10, -20, 20, -30, 30, -40, 40, -50, 50]) == 130',
    61: 'assert candidate(lane1=[-10, -20, 30, 40, -50, 60, -70, 80, -90, 100], lane2=[100, -90, 80, -70, 60, -50, 40, -30, 20, -10]) == 210',
    62: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30, 40, -40, 50], lane2=[50, -40, 30, -20, 10, -10, 20, -30, 40]) == 90',
    63: 'assert candidate(lane1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], lane2=[10, -9, 8, -7, 6, -5, 4, -3, 2, -1]) == 64',
    64: 'assert candidate(lane1=[10, 20, -30, 40, 50, -60, 70, -80, 90, 100], lane2=[-100, 90, -80, 70, -60, 50, -40, 30, -20, 10]) == 320',
    65: 'assert candidate(lane1=[10, -20, 30, -40, 50, -60, 70, -80, 90], lane2=[-10, 20, -30, 40, -50, 60, -70, 80, -90]) == 240',
    66: 'assert candidate(lane1=[10, -10, 10, -10, 10, -10, 10, -10, 10, -10], lane2=[-10, 10, -10, 10, -10, 10, -10, 10, -10, 10]) == 30',
    68: 'assert candidate(lane1=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10], lane2=[10, -10, 10, -10, 10, -10, 10, -10, 10, -10]) == 100',
    69: 'assert candidate(lane1=[10, -10, 20, -20, 30, -30], lane2=[-30, 30, -20, 20, -10, 10]) == 70',
    70: 'assert candidate(lane1=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], lane2=[-1000, -900, -800, -700, -600, -500, -400, -300, -200, -100]) == 5500',
    71: 'assert candidate(lane1=[-1000000000, 1000000000, -1000000000, 1000000000, -1000000000, 1000000000, -1000000000, 1000000000, -1000000000], lane2=[1000000000, -1000000000, 1000000000, -1000000000, 1000000000, -1000000000, 1000000000, -1000000000, 1000000000]) == 3000000000',
    72: 'assert candidate(lane1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], lane2=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]) == 55',
    73: 'assert candidate(lane1=[1, 2, 3, -1, -2, -3, 4, 5, 6], lane2=[-1, -2, -3, 1, 2, 3, -4, -5, -6]) == 27',
    74: 'assert candidate(lane1=[5, 3, -2, 8, -7, 10, -1, 12, -4, 6], lane2=[-6, 4, 1, -10, 7, -8, 2, -12, 4, -5]) == 44',
    75: 'assert candidate(lane1=[100, -50, 200, -150, 300, -200, 400, -250, 500, -300], lane2=[-50, 100, -150, 200, -250, 300, -350, 400, -450, 500]) == 1500',
    77: 'assert candidate(lane1=[1000000000, -1000000000, 1000000000, -1000000000, 1000000000], lane2=[-1000000000, 1000000000, -1000000000, 1000000000, -1000000000]) == 3000000000',
    78: 'assert candidate(lane1=[1000000000, 1000000000, 1000000000, 1000000000, 1000000000], lane2=[-1000000000, -1000000000, -1000000000, -1000000000, -1000000000]) == 5000000000',
    79: 'assert candidate(lane1=[1, -2, 3, -4, 5, -6, 7, -8, 9], lane2=[-9, 8, -7, 6, -5, 4, -3, 2, -1]) == 18',
    80: 'assert candidate(lane1=[0, 0, 0, 0, 0], lane2=[0, 0, 0, 0, 0]) == 0',
    81: 'assert candidate(lane1=[1, -1, 2, -2, 3, -3, 4, -4], lane2=[-1, 1, -2, 2, -3, 3, -4, 4]) == 10',
    82: 'assert candidate(lane1=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], lane2=[-1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1, -1]) == 15',
    83: 'assert candidate(lane1=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, -1000, -900, -800, -700, -600, -500, -400, -300, -200, -100], lane2=[-100, -200, -300, -400, -500, -600, -700, -800, -900, -1000, 1000, 900, 800, 700, 600, 500, 400, 300, 200, 100]) == 11000',
    84: 'assert candidate(lane1=[1, 2, 3, -4, 5, -6, 7, 8, 9, -10], lane2=[-1, -2, -3, 4, -5, 6, -7, -8, -9, 10]) == 37',
    85: 'assert candidate(lane1=[100, 200, 300, 400, 500, -600, -700, -800, -900], lane2=[-100, -200, -300, -400, -500, 600, 700, 800, 900]) == 4500',
    86: 'assert candidate(lane1=[100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100], lane2=[-100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100, -100, 100]) == 300',
    87: 'assert candidate(lane1=[1, 2, -3, 4, 5, -6, 7, -8, 9, 10], lane2=[-1, -2, 3, -4, -5, 6, -7, 8, -9, -10]) == 37',
    88: 'assert candidate(lane1=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39], lane2=[2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40]) == 420',
    89: 'assert candidate(lane1=[-1, -2, -3, -4, -5], lane2=[1, 2, 3, 4, 5]) == 15',
    90: 'assert candidate(lane1=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10], lane2=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 55',
    91: 'assert candidate(lane1=[1, -2, 3, -4, 5, -6, 7, -8, 9, -10, 11, -12, 13, -14, 15], lane2=[-1, 2, -3, 4, -5, 6, -7, 8, -9, 10, -11, 12, -13, 14, -15]) == 42',
    92: 'assert candidate(lane1=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0], lane2=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 10',
    93: 'assert candidate(lane1=[100, 200, 300, -400, -500, 600, 700, -800, 900, 1000], lane2=[-100, -200, -300, 400, 500, -600, -700, 800, -900, -1000]) == 4000',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
