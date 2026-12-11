"""
Validation for LeetCode problem: maximum-manhattan-distance-after-k-changes (question 3443, Medium)

Usage:
    python3 maximum-manhattan-distance-after-k-changes.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxDistance'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 106 of the CSV's 108 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [67, 77]
TESTS = {
    0: "assert candidate(s='NSWWEW', k=3) == 6",
    1: "assert candidate(s='EEEEEE', k=0) == 6",
    2: "assert candidate(s='NNN', k=0) == 3",
    3: "assert candidate(s='NWSE', k=1) == 3",
    4: "assert candidate(s='EEEE', k=4) == 4",
    5: "assert candidate(s='NNNN', k=0) == 4",
    6: "assert candidate(s='SSSSS', k=5) == 5",
    7: "assert candidate(s='NNNSSS', k=3) == 6",
    8: "assert candidate(s='WEWEWEW', k=1) == 3",
    9: "assert candidate(s='NSEW', k=4) == 4",
    10: "assert candidate(s='NENENE', k=2) == 6",
    11: "assert candidate(s='EEEEEE', k=2) == 6",
    12: "assert candidate(s='NESW', k=2) == 4",
    13: "assert candidate(s='NESW', k=0) == 2",
    14: "assert candidate(s='NNNSSS', k=2) == 5",
    15: "assert candidate(s='NSEW', k=0) == 1",
    16: "assert candidate(s='WWWW', k=4) == 4",
    17: "assert candidate(s='NNSSEW', k=2) == 5",
    18: "assert candidate(s='EEEEE', k=3) == 5",
    19: "assert candidate(s='EWEWWE', k=0) == 1",
    20: "assert candidate(s='NEENSWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWW', k=25) == 83",
    21: "assert candidate(s='EWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEWEW', k=100) == 124",
    22: "assert candidate(s='NNSSSSSSNNSSSSSS', k=5) == 16",
    23: "assert candidate(s='NNSWWSWWSSSWSSS', k=6) == 15",
    24: "assert candidate(s='EEEEEEEEEEEEEEEEEEE', k=15) == 19",
    25: "assert candidate(s='NNNSSSWWEEEEE', k=12) == 13",
    26: "assert candidate(s='NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN', k=20) == 38",
    27: "assert candidate(s='WSSSNNNEEEWWWEWWWSSEENEEEEEWWEWWEWEEWWWW', k=15) == 34",
    28: "assert candidate(s='NNNSSSSEEEEEWWWWWW', k=5) == 14",
    29: "assert candidate(s='SSSSSSSSSS', k=10) == 10",
    30: "assert candidate(s='EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE', k=10) == 108",
    31: "assert candidate(s='NNNEEESWWWWW', k=5) == 12",
    32: "assert candidate(s='EEEEWWWWEEEEWWWWEEEEWWWW', k=20) == 24",
    33: "assert candidate(s='EWWWNNEEESSSSS', k=7) == 14",
    34: "assert candidate(s='NESWNESWNESWNESWNESW', k=10) == 20",
    35: "assert candidate(s='NNNNNSSSSS', k=5) == 10",
    36: "assert candidate(s='EEEEEEEEEEWWWWWWWWWW', k=10) == 20",
    37: "assert candidate(s='EEEEEEEEEEEEEEE', k=7) == 15",
    38: "assert candidate(s='NNNSSSSSSSSSSEEEEEEEWWWWWWWWWWWWWW', k=15) == 34",
    39: "assert candidate(s='NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN', k=20) == 118",
    40: "assert candidate(s='NENEWENEWENEWENEWENEWENEWENEWENEWENEWENEWEN', k=12) == 43",
    41: "assert candidate(s='NESESWNWSWNENWSESNWENS', k=7) == 15",
    42: "assert candidate(s='E', k=1) == 1",
    43: "assert candidate(s='NESEWESWESWNWNEN', k=12) == 16",
    44: "assert candidate(s='NENWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNWENWNWNWSWNWNW', k=30) == 116",
    45: "assert candidate(s='WWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWWEWW', k=10) == 57",
    46: "assert candidate(s='NENWNWNWSENWSW', k=4) == 14",
    47: "assert candidate(s='NENENENENENENENENEN', k=10) == 19",
    48: "assert candidate(s='NSEWNNSEWNNSEWNNSEWNNSEWNNSEWNNSEW', k=15) == 34",
    49: "assert candidate(s='WNNNWWNNEEENSSS', k=7) == 15",
    50: "assert candidate(s='NESWNESWNESWNESWNESWNESWNESWNESWNESWNESWNESW', k=10) == 22",
    51: "assert candidate(s='SSSSSSSSSSSSSSSSSSS', k=10) == 19",
    52: "assert candidate(s='WWSWNWNWNWWSWNWSWWSWNWNW', k=15) == 24",
    53: "assert candidate(s='NENENENENENENENENENENE', k=20) == 22",
    54: "assert candidate(s='EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE', k=10) == 36",
    55: "assert candidate(s='NESENESWNWSWNENE', k=7) == 16",
    56: "assert candidate(s='NNNNSSSSSSSSEEEE', k=10) == 16",
    57: "assert candidate(s='EWSWNESWNWESWNESWNWESWNESWNWESWNESWNWESWNWESW', k=15) == 37",
    58: "assert candidate(s='EEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE', k=25) == 49",
    59: "assert candidate(s='WNWWSWEESSNNNSSWWS', k=12) == 18",
    60: "assert candidate(s='NENWSWESWNENWSWESWNENWSW', k=15) == 24",
    61: "assert candidate(s='WSSSWNWEWEW', k=5) == 11",
    62: "assert candidate(s='WWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWWW', k=30) == 50",
    63: "assert candidate(s='SWNESWSESWSWSEWSEWSEWSEWSEWSEWSEWSEWSEWSEWS', k=25) == 43",
    64: "assert candidate(s='NNNSSSSSSSSSSSSSSSSS', k=5) == 20",
    65: "assert candidate(s='SSSSWWWWNNNNEEEE', k=10) == 16",
    66: "assert candidate(s='SSSSSSSSSSEEEEEEEEEEWWWWWWWWWWWNNNNNNNNNNN', k=20) == 42",
    68: "assert candidate(s='NSEWNESEWNESEWNESEWNESEW', k=15) == 24",
    69: "assert candidate(s='SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS', k=30) == 40",
    70: "assert candidate(s='NNNSSWSSWEEWWNNNSSW', k=10) == 19",
    71: "assert candidate(s='EEWWEWNEWEWNENW', k=10) == 15",
    72: "assert candidate(s='SSSSSSSSSSNNNNNNNNNNEEEEEEEEEEWWWWWWWWWW', k=10) == 30",
    73: "assert candidate(s='NSWWWNWWWNWSW', k=5) == 13",
    74: "assert candidate(s='NNNWWWEESSEENNNWWEESSEENNNWWEESSEENNNWWEESSEENNNWWEESSEENNNWWEESSEENNN', k=25) == 70",
    75: "assert candidate(s='WNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNWNW', k=50) == 125",
    76: "assert candidate(s='EESSWWNNNNNSSSWEWEWNWNWSSNENENESWEWEWWSWWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWWSWSWSWWSWSW', k=50) == 120",
    78: "assert candidate(s='NENEWNWNENEW', k=6) == 12",
    79: "assert candidate(s='NNNNEEEEWWWWSSSSNNNNEEEEWWWWSSSS', k=20) == 32",
    80: "assert candidate(s='WWSWWSWWSWWSWWSWWSWWSWWSWWSWWSWWSWWSWWSWWSWW', k=20) == 44",
    81: "assert candidate(s='SWWNSWEWNEWNNSWEN', k=6) == 17",
    82: "assert candidate(s='NNNNNSSSSSNEEWWW', k=3) == 9",
    83: "assert candidate(s='EEENSSSSSNWWSWEEWEESSSNWWSWEEW', k=10) == 29",
    84: "assert candidate(s='NNSWNNWSSWNNWSSW', k=8) == 16",
    85: "assert candidate(s='SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS', k=15) == 114",
    86: "assert candidate(s='SWWNSESNWNENWNWS', k=8) == 16",
    87: "assert candidate(s='NSEWNESEWNESEW', k=8) == 14",
    88: "assert candidate(s='NSSSNSSSNSSSNSSSNSSSNSSSNSSSNSSSNSSSNSSSNSSS', k=15) == 44",
    89: "assert candidate(s='WSSSWWSSSWWSSSWWSSSWW', k=15) == 21",
    90: "assert candidate(s='EESSWWNN', k=4) == 8",
    91: "assert candidate(s='SSSSNNNNSSSSNNNN', k=8) == 16",
    92: "assert candidate(s='NSSSNSEWEEW', k=5) == 11",
    93: "assert candidate(s='NSEWSEWNSEW', k=2) == 6",
    94: "assert candidate(s='SSSSNNNNWWWWEEEEWWWWWWWWWSSSSSSSSSNNNNNNNNNNEEEEEEEEENNNNNNNNNNWWWWWWWWWEEEEEEEEESSSSSSSSSSSSSNNNNNNNNNNNNWWWWWWWW', k=25) == 70",
    95: "assert candidate(s='NNNNNNNNNNNSSSSSSSSSSSSSSSSSSSSSSSSSSS', k=15) == 38",
    96: "assert candidate(s='NWNWNWNWNWNSNSNSNS', k=7) == 18",
    97: "assert candidate(s='SSSSSSSSSSSSSSSS', k=10) == 16",
    98: "assert candidate(s='EWNESWNWNENEWNEWWNWNWNE', k=15) == 23",
    99: "assert candidate(s='N', k=0) == 1",
    100: "assert candidate(s='WENWENWENWENWENWENWENWENWENWENWENWENWENWENWE', k=30) == 44",
    101: "assert candidate(s='NEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE', k=10) == 43",
    102: "assert candidate(s='EWEWNEWNENW', k=7) == 11",
    103: "assert candidate(s='SNENWNWNWNENEWSNWNWNWNWNWNWNWNW', k=12) == 31",
    104: "assert candidate(s='NNNNWWWWSSSSEEEEWWWWSSSSEEEEWWWWSSSSEEEE', k=25) == 40",
    105: "assert candidate(s='NNSWWNWWSWNESEWEEWSSSNNNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWESWNWES', k=40) == 103",
    106: "assert candidate(s='NENENENENENENENENENENENENENENENENENENENENENENENENENENENENENE', k=20) == 60",
    107: "assert candidate(s='NNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEEWWNNSSEE', k=30) == 62",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
