"""
Validation for LeetCode problem: maximum-difference-between-even-and-odd-frequency-ii (question 3445, Hard)

Usage:
    python3 maximum-difference-between-even-and-odd-frequency-ii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxDifference'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 105 of the CSV's 137 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [0, 5, 6, 11, 13, 15, 16, 17, 18, 19, 21, 27, 28, 31, 37, 43, 45, 47, 51, 53, 58, 60, 62, 64, 70, 75, 83, 100, 109, 110, 122, 125]
TESTS = {
    1: "assert candidate(s='1010101010', k=4) == 1",
    2: "assert candidate(s='000111', k=2) == 1",
    3: "assert candidate(s='101010101', k=4) == 1",
    4: "assert candidate(s='444333222111', k=6) == 1",
    7: "assert candidate(s='111222333', k=6) == 1",
    8: "assert candidate(s='110', k=3) == -1",
    9: "assert candidate(s='1122211', k=3) == 1",
    10: "assert candidate(s='0123401234', k=5) == -1",
    12: "assert candidate(s='111223344', k=5) == 1",
    14: "assert candidate(s='12233', k=4) == -1",
    20: "assert candidate(s='012340123', k=3) == -1",
    22: "assert candidate(s='111222333', k=5) == 1",
    23: "assert candidate(s='101010101010', k=5) == 1",
    24: "assert candidate(s='000111000', k=5) == 1",
    25: "assert candidate(s='432101234', k=4) == -1",
    26: "assert candidate(s='33333322222111111', k=7) == 3",
    29: "assert candidate(s='101010101010101010101010101010101010101010101010', k=20) == 1",
    30: "assert candidate(s='012340123401234', k=11) == 1",
    32: "assert candidate(s='012340123401234', k=8) == 1",
    33: "assert candidate(s='44332211004433221100', k=12) == 1",
    34: "assert candidate(s='111222333444000', k=7) == 1",
    35: "assert candidate(s='222222111111000000333333', k=12) == 3",
    36: "assert candidate(s='444000111222', k=7) == 1",
    38: "assert candidate(s='11222333444', k=7) == 1",
    39: "assert candidate(s='12343211234321', k=5) == 1",
    40: "assert candidate(s='012340123401234', k=5) == 1",
    41: "assert candidate(s='432104321043210', k=5) == 1",
    42: "assert candidate(s='000111222333444000111222333444', k=15) == 1",
    44: "assert candidate(s='4333222211110000', k=7) == 1",
    46: "assert candidate(s='2222111122221111', k=8) == 3",
    48: "assert candidate(s='32104321043210432104321043210', k=11) == 1",
    49: "assert candidate(s='121212121212121', k=9) == 1",
    50: "assert candidate(s='4040404040404040', k=9) == 1",
    52: "assert candidate(s='4321043210432104321043210', k=7) == 1",
    54: "assert candidate(s='1010101010101010101010101010', k=10) == 1",
    55: "assert candidate(s='333322221111000044443333222211110000', k=16) == 3",
    56: "assert candidate(s='010101010101010101', k=5) == 1",
    57: "assert candidate(s='00001111222233334444', k=10) == 1",
    59: "assert candidate(s='1001001001001', k=9) == 3",
    61: "assert candidate(s='123123123123123123123', k=12) == 1",
    63: "assert candidate(s='123412341234123412341234', k=12) == 1",
    65: "assert candidate(s='0011223344', k=6) == -1",
    66: "assert candidate(s='111222333444', k=9) == 1",
    67: "assert candidate(s='123401234012340', k=8) == 1",
    68: "assert candidate(s='000111222333444', k=8) == 1",
    69: "assert candidate(s='12221111222211112222', k=10) == 3",
    71: "assert candidate(s='123212321232123', k=7) == 3",
    72: "assert candidate(s='01234012340123401234', k=10) == 1",
    73: "assert candidate(s='314213421342134213', k=6) == 1",
    74: "assert candidate(s='404040404040404040', k=15) == 1",
    76: "assert candidate(s='1223333321', k=7) == 3",
    77: "assert candidate(s='12321232123212321', k=10) == 3",
    78: "assert candidate(s='123412341234', k=6) == 1",
    79: "assert candidate(s='444333222111000444333222111000444', k=12) == 3",
    80: "assert candidate(s='0011223344', k=7) == -1",
    81: "assert candidate(s='12233322333223332233322333', k=12) == 7",
    82: "assert candidate(s='0000000011111111222222223333333344444444', k=18) == 5",
    84: "assert candidate(s='44443333222211110000', k=12) == 1",
    85: "assert candidate(s='422411422411', k=6) == 1",
    86: "assert candidate(s='1221221221221221221221221221221', k=13) == 9",
    87: "assert candidate(s='432104321043210', k=7) == 1",
    88: "assert candidate(s='222111000333222111000333222111000', k=15) == 3",
    89: "assert candidate(s='1111100000222223333344444', k=15) == 3",
    90: "assert candidate(s='11223344001122334400', k=10) == 1",
    91: "assert candidate(s='333444333444333444333444333444333444', k=18) == 3",
    92: "assert candidate(s='432104321043210', k=8) == 1",
    93: "assert candidate(s='012340123401234', k=10) == 1",
    94: "assert candidate(s='2222111100004444', k=10) == 1",
    95: "assert candidate(s='101010101010101', k=8) == 1",
    96: "assert candidate(s='4321043210432104321043210', k=11) == 1",
    97: "assert candidate(s='123423143214321', k=5) == 1",
    98: "assert candidate(s='122122122122122122122122122122122122122122122122', k=10) == 15",
    99: "assert candidate(s='444444333333222222111111000000', k=15) == 3",
    101: "assert candidate(s='1112222233333334444444444', k=15) == 7",
    102: "assert candidate(s='121212121212121212121212121', k=13) == 1",
    103: "assert candidate(s='001122001122001122', k=10) == 1",
    104: "assert candidate(s='12341234123412341234', k=14) == 1",
    105: "assert candidate(s='123123123123123123', k=8) == 1",
    106: "assert candidate(s='44332211000044332211', k=12) == 1",
    107: "assert candidate(s='11111222223333344444', k=10) == 3",
    108: "assert candidate(s='1234012340', k=5) == -1",
    111: "assert candidate(s='0000111100001111', k=8) == 3",
    112: "assert candidate(s='2222222111111', k=7) == 5",
    113: "assert candidate(s='11112222333344440000', k=10) == 1",
    114: "assert candidate(s='000111222333444', k=9) == 1",
    115: "assert candidate(s='000111222333444000111', k=15) == 1",
    116: "assert candidate(s='00110011001100110011001100110011', k=14) == 1",
    117: "assert candidate(s='012340123401234', k=7) == 1",
    118: "assert candidate(s='012012012012', k=5) == 1",
    119: "assert candidate(s='10101010101010101010101010101010', k=15) == 1",
    120: "assert candidate(s='122331223312233', k=5) == 3",
    121: "assert candidate(s='333332222221111111', k=12) == 5",
    123: "assert candidate(s='3333222211110000', k=8) == 1",
    124: "assert candidate(s='000111222333444', k=7) == 1",
    126: "assert candidate(s='432101234321012', k=6) == 1",
    127: "assert candidate(s='123123123123', k=6) == 1",
    128: "assert candidate(s='012340123401234012340123401234012340123401234', k=20) == 1",
    129: "assert candidate(s='222222222111111111000000000', k=12) == 7",
    130: "assert candidate(s='122112211221122', k=5) == 1",
    131: "assert candidate(s='01010101010101010101010', k=20) == 1",
    132: "assert candidate(s='420240240240240', k=8) == 1",
    133: "assert candidate(s='1234023412340234', k=7) == 1",
    134: "assert candidate(s='122221111222211', k=9) == 3",
    135: "assert candidate(s='1112222211133344444444', k=18) == 3",
    136: "assert candidate(s='211221122112211221122112211', k=13) == 1",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
