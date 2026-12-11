"""
Validation for LeetCode problem: maximize-score-after-pair-deletions (question 3496, Medium)

Usage:
    python3 maximize-score-after-pair-deletions.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxScore'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 99 of the CSV's 101 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [47, 52]
TESTS = {
    0: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 8',
    1: 'assert candidate(nums=[5, -1, 4, 2]) == 7',
    2: 'assert candidate(nums=[10000, -10000, 10000, -10000, 10000]) == 20000',
    3: 'assert candidate(nums=[1, 2, 3]) == 5',
    4: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 52',
    5: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 52',
    6: 'assert candidate(nums=[1]) == 0',
    7: 'assert candidate(nums=[-5, 5, -5, 5, -5, 5]) == 0',
    8: 'assert candidate(nums=[1, 2]) == 0',
    9: 'assert candidate(nums=[10, -10, 20, -20, 30, -30, 40, -40, 50]) == 90',
    10: 'assert candidate(nums=[5, 1, 5, 1, 5, 1, 5, 1, 5, 1]) == 24',
    11: 'assert candidate(nums=[2, 4, 1]) == 6',
    12: 'assert candidate(nums=[-1, -2, -3, -4, -5]) == -10',
    13: 'assert candidate(nums=[-5, -4, -3, -2, -1]) == -10',
    14: 'assert candidate(nums=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1]) == 0',
    15: 'assert candidate(nums=[10000, -10000, 10000, -10000, 10000]) == 20000',
    16: 'assert candidate(nums=[1, 2, 3, 4, 5]) == 14',
    17: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 8',
    18: 'assert candidate(nums=[10, -10, 20, -20, 30]) == 50',
    19: 'assert candidate(nums=[0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) == 0',
    20: 'assert candidate(nums=[100, -50, 200, -300, 400, -500, 600, -700, 800, -900]) == -250',
    21: 'assert candidate(nums=[1, 2]) == 0',
    22: 'assert candidate(nums=[0, 0, 0, 0, 0]) == 0',
    23: 'assert candidate(nums=[1, -1, 2, -2, 3, -3]) == 0',
    24: 'assert candidate(nums=[1, 2, 3]) == 5',
    25: 'assert candidate(nums=[29, 27, 25, 23, 21, 19, 17, 15, 13, 11, 9, 7, 5, 3, 1]) == 224',
    26: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31]) == 252',
    27: 'assert candidate(nums=[100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110]) == 1055',
    28: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500]) == 11900',
    29: 'assert candidate(nums=[10, -10, 20, -20, 30, -30, 40, -40, 50, -50, 60, -60, 70, -70, 80, -80, 90, -90, 100, -100]) == 0',
    30: 'assert candidate(nums=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -11, -12, -13, -14, -15, -16, -17, -18, -19, -20]) == -171',
    31: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]) == 5200',
    32: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 900, 800, 700, 600, 500, 400, 300, 200, 100]) == 9900',
    33: 'assert candidate(nums=[0, 1, 0, -1, 0, 2, 0, -2, 0, 3, 0, -3, 0, 4, 0, -4, 0, 5, 0, -5]) == 5',
    34: 'assert candidate(nums=[1000, -1000, 500, -500, 250, -250, 125, -125, 62, -62]) == 500',
    35: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29]) == 224',
    36: 'assert candidate(nums=[5, -5, 5, -5, 5, -5, 5, -5, 5, -5]) == 0',
    37: 'assert candidate(nums=[100, -100, 200, -200, 300, -300, 400, -400, 500, -500]) == 0',
    38: 'assert candidate(nums=[100, 100, -50, -50, 200, -300, 400, -500, 600, -700]) == -100',
    39: 'assert candidate(nums=[1, -2, 3, -4, 5, -6, 7, -8, 9, -10, 11, -12, 13, -14, 15, -16, 17, -18, 19, -20]) == -9',
    40: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500, 1600, 1700, 1800, 1900, 2000]) == 20700',
    41: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130]) == 900',
    42: 'assert candidate(nums=[99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110]) == 1055',
    43: 'assert candidate(nums=[-1, -3, -5, -7, -9, -11, -13, -15, -17, -19]) == -64',
    44: 'assert candidate(nums=[3, 1, -2, 5, 7, -10, 15]) == 29',
    45: 'assert candidate(nums=[-10, -20, -30, -40, -50, -60, -70, -80, -90, -100, -110, -120, -130]) == -780',
    46: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 28',
    48: 'assert candidate(nums=[1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10]) == 65',
    49: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 90, 80, 70, 60, 50, 40, 30, 20, 10]) == 990',
    50: 'assert candidate(nums=[10, -20, 30, -40, 50, -60, 70]) == 100',
    51: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]) == 324',
    53: 'assert candidate(nums=[-10, 100, -20, 200, -30, 300, -40, 400]) == 820',
    54: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, 1, 2, 3, 4, 5]) == 30',
    55: 'assert candidate(nums=[1000, -1000, 2000, -2000, 3000, -3000, 4000, -4000, 5000, -5000]) == 0',
    56: 'assert candidate(nums=[5, 1, 3, 7, 9, 2, 6, 4, 8, 10, 12, 14]) == 77',
    57: 'assert candidate(nums=[5, 3, 8, 1, 9, 4, 7, 6, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 202',
    58: 'assert candidate(nums=[10, 9, 8, 7, 6, 5, 4, 3, 2, 1]) == 52',
    59: 'assert candidate(nums=[1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 6, -6, 7, -7, 8, -8, 9, -9, 10, -10]) == 0',
    60: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]) == 96',
    61: 'assert candidate(nums=[-1, -3, -5, -7, -9, -11, -13, -15, -17, -19, -21, -23, -25, -27, -29]) == -196',
    62: 'assert candidate(nums=[-10, -20, -30, -40, -50, -60, -70, -80, -90, -100, -110]) == -550',
    63: 'assert candidate(nums=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1]) == 2',
    64: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 119',
    65: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, -500, -400, -300, -200, -100]) == 4500',
    66: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == 52',
    67: 'assert candidate(nums=[1, -2, 3, -4, 5, -6, 7, -8, 9, -10]) == -4',
    68: 'assert candidate(nums=[-1, 2, -3, 4, -5, 6]) == 4',
    69: 'assert candidate(nums=[10000, -10000, 10000, -10000, 10000, -10000]) == 0',
    70: 'assert candidate(nums=[100, 200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100]) == 6500',
    71: 'assert candidate(nums=[3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]) == 43',
    72: 'assert candidate(nums=[1, 3, 2, 5, 4, 7, 6, 9, 8, 11, 10, 13, 12, 15, 14]) == 119',
    73: 'assert candidate(nums=[-100, -200, 300, 400, -500, 600]) == 800',
    74: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]) == 750',
    75: 'assert candidate(nums=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == 207',
    76: 'assert candidate(nums=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]) == 119',
    77: 'assert candidate(nums=[-10, -9, -8, -7, -6, -5, -4, -3, -2, -1]) == -36',
    78: 'assert candidate(nums=[1000, -999, 888, -777, 666, -555, 444, -333, 222, -111]) == 556',
    79: 'assert candidate(nums=[10, -20, 30, -40, 50, -60, 70, -80, 90, -100]) == -40',
    80: 'assert candidate(nums=[1, 3, 5, 7, 9, 11, 13]) == 48',
    81: 'assert candidate(nums=[3, 1, 2, 4, 5, 6]) == 18',
    82: 'assert candidate(nums=[-1, 1, -2, 2, -3, 3, -4, 4, -5, 5, -6, 6, -7, 7, -8, 8, -9, 9, -10, 10]) == 1',
    83: 'assert candidate(nums=[5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5]) == 5',
    84: 'assert candidate(nums=[-1, 2, -3, 4, -5, 6, -7, 8, -9, 10]) == 6',
    85: 'assert candidate(nums=[5, 3, 8, 2, 4, 7, 1, 6, 9, 0]) == 39',
    86: 'assert candidate(nums=[-100, -101, -102, -103, -104, -105, -106, -107, -108, -109, -110]) == -1045',
    87: 'assert candidate(nums=[-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]) == -36',
    88: 'assert candidate(nums=[1, -1, 2, -2, 3, -3, 4, -4, 5, -5]) == 0',
    89: 'assert candidate(nums=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 520',
    90: 'assert candidate(nums=[5, -1, 4, 2, 3, 6, -2, 8, -3, 7]) == 26',
    91: 'assert candidate(nums=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]) == 18',
    92: 'assert candidate(nums=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1]) == 0',
    93: 'assert candidate(nums=[-1000, 2000, -3000, 4000, -5000, 6000, -7000, 8000, -9000, 10000]) == 6000',
    94: 'assert candidate(nums=[9, 8, 7, 6, 5, 4, 3, 2, 1, 0]) == 44',
    95: 'assert candidate(nums=[5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5]) == 70',
    96: 'assert candidate(nums=[1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]) == 231',
    97: 'assert candidate(nums=[1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1]) == 0',
    98: 'assert candidate(nums=[100, -50, 25, -10, 15, 20, -30]) == 120',
    99: 'assert candidate(nums=[0, 10000, -10000, 10000, -10000, 0, 10000, -10000, 10000, -10000]) == 10000',
    100: 'assert candidate(nums=[1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000]) == 52000',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
