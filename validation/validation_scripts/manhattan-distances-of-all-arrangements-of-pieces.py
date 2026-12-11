"""
Validation for LeetCode problem: manhattan-distances-of-all-arrangements-of-pieces (question 3426, Hard)

Usage:
    python3 manhattan-distances-of-all-arrangements-of-pieces.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().distanceSum'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 89 of the CSV's 89 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: 'assert candidate(m=5, n=5, k=5) == 1771000',
    1: 'assert candidate(m=100, n=100, k=10) == 384963906',
    2: 'assert candidate(m=10, n=10, k=20) == 80781589',
    3: 'assert candidate(m=1, n=4, k=3) == 20',
    4: 'assert candidate(m=10, n=10, k=10) == 800580356',
    5: 'assert candidate(m=10, n=10, k=5) == 19167965',
    6: 'assert candidate(m=3, n=3, k=4) == 1512',
    7: 'assert candidate(m=2, n=2, k=2) == 8',
    8: 'assert candidate(m=5, n=5, k=25) == 1000',
    9: 'assert candidate(m=50, n=50, k=200) == 461891397',
    10: 'assert candidate(m=20, n=20, k=100) == 642676804',
    11: 'assert candidate(m=1000, n=1, k=500) == 349233848',
    12: 'assert candidate(m=20, n=20, k=40) == 112638724',
    13: 'assert candidate(m=100, n=100, k=100) == 981249729',
    14: 'assert candidate(m=4, n=11, k=22) == 286084962',
    15: 'assert candidate(m=7, n=7, k=10) == 742720485',
    16: 'assert candidate(m=7, n=8, k=20) == 830928354',
    17: 'assert candidate(m=50, n=50, k=250) == 133218151',
    18: 'assert candidate(m=100, n=100, k=200) == 917140960',
    19: 'assert candidate(m=25, n=35, k=500) == 268900107',
    20: 'assert candidate(m=8, n=5, k=10) == 293801805',
    21: 'assert candidate(m=8, n=7, k=30) == 245055662',
    22: 'assert candidate(m=25, n=20, k=10) == 467663753',
    23: 'assert candidate(m=3, n=9, k=8) == 248648400',
    24: 'assert candidate(m=15, n=15, k=50) == 144305104',
    25: 'assert candidate(m=2, n=8, k=5) == 145600',
    26: 'assert candidate(m=100, n=1, k=50) == 596684460',
    27: 'assert candidate(m=2, n=10, k=15) == 6511680',
    28: 'assert candidate(m=15, n=15, k=20) == 814749998',
    29: 'assert candidate(m=7, n=7, k=49) == 5488',
    30: 'assert candidate(m=5, n=20, k=20) == 350976988',
    31: 'assert candidate(m=3, n=30, k=15) == 694221074',
    32: 'assert candidate(m=2, n=10, k=9) == 24186240',
    33: 'assert candidate(m=50, n=2, k=49) == 464438831',
    34: 'assert candidate(m=100, n=1, k=10) == 642930774',
    35: 'assert candidate(m=15, n=10, k=50) == 608985873',
    36: 'assert candidate(m=12, n=15, k=120) == 614641576',
    37: 'assert candidate(m=100, n=100, k=1000) == 934487950',
    38: 'assert candidate(m=2, n=20, k=20) == 162144738',
    39: 'assert candidate(m=6, n=9, k=30) == 84183825',
    40: 'assert candidate(m=9, n=4, k=15) == 395647069',
    41: 'assert candidate(m=10, n=10, k=15) == 633547079',
    42: 'assert candidate(m=20, n=15, k=100) == 132852497',
    43: 'assert candidate(m=8, n=9, k=40) == 353742539',
    44: 'assert candidate(m=3, n=7, k=6) == 2713200',
    45: 'assert candidate(m=9, n=9, k=40) == 14076899',
    46: 'assert candidate(m=10, n=5, k=15) == 518666205',
    47: 'assert candidate(m=25, n=25, k=300) == 287498383',
    48: 'assert candidate(m=50, n=50, k=125) == 203227794',
    49: 'assert candidate(m=20, n=5, k=10) == 725438',
    50: 'assert candidate(m=7, n=7, k=14) == 685863003',
    51: 'assert candidate(m=50, n=2, k=100) == 85800',
    52: 'assert candidate(m=4, n=6, k=12) == 594914320',
    53: 'assert candidate(m=15, n=7, k=50) == 236557592',
    54: 'assert candidate(m=1, n=1000, k=10) == 122738391',
    55: 'assert candidate(m=1, n=100, k=50) == 596684460',
    56: 'assert candidate(m=4, n=12, k=20) == 723849533',
    57: 'assert candidate(m=9, n=11, k=99) == 32340',
    58: 'assert candidate(m=50, n=50, k=100) == 31872683',
    59: 'assert candidate(m=6, n=7, k=21) == 662311702',
    60: 'assert candidate(m=12, n=5, k=35) == 152704514',
    61: 'assert candidate(m=6, n=6, k=10) == 753633765',
    62: 'assert candidate(m=7, n=8, k=15) == 927055315',
    63: 'assert candidate(m=20, n=15, k=120) == 745855507',
    64: 'assert candidate(m=8, n=9, k=45) == 569458134',
    65: 'assert candidate(m=100, n=100, k=50) == 106535598',
    66: 'assert candidate(m=9, n=12, k=54) == 458241022',
    67: 'assert candidate(m=100, n=100, k=10000) == 332999979',
    68: 'assert candidate(m=3, n=8, k=24) == 1012',
    69: 'assert candidate(m=20, n=5, k=50) == 543733780',
    70: 'assert candidate(m=50, n=2, k=10) == 281508913',
    71: 'assert candidate(m=7, n=3, k=10) == 52907400',
    72: 'assert candidate(m=10, n=10, k=50) == 434987024',
    73: 'assert candidate(m=6, n=6, k=18) == 982764729',
    74: 'assert candidate(m=5, n=10, k=25) == 329316644',
    75: 'assert candidate(m=6, n=5, k=20) == 931360310',
    76: 'assert candidate(m=7, n=5, k=15) == 136117652',
    77: 'assert candidate(m=40, n=40, k=1200) == 350729036',
    78: 'assert candidate(m=15, n=20, k=100) == 132852497',
    79: 'assert candidate(m=100, n=100, k=5) == 666666283',
    80: 'assert candidate(m=1000, n=1, k=10) == 122738391',
    81: 'assert candidate(m=15, n=15, k=100) == 268949671',
    82: 'assert candidate(m=50, n=50, k=500) == 833366694',
    83: 'assert candidate(m=75, n=75, k=300) == 770041881',
    84: 'assert candidate(m=20, n=5, k=15) == 541933847',
    85: 'assert candidate(m=20, n=25, k=100) == 883287723',
    86: 'assert candidate(m=1, n=1000, k=500) == 349233848',
    87: 'assert candidate(m=7, n=6, k=20) == 753814653',
    88: 'assert candidate(m=30, n=30, k=90) == 482659936',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
