"""
Validation for LeetCode problem: maximize-active-section-with-trade-i (question 3499, Medium)

Usage:
    python3 maximize-active-section-with-trade-i.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxActiveSectionsAfterTrade'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 88 of the CSV's 88 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(s='01010') == 4",
    1: "assert candidate(s='1000100') == 7",
    2: "assert candidate(s='010101010') == 6",
    3: "assert candidate(s='1001001001') == 8",
    4: "assert candidate(s='11111') == 5",
    5: "assert candidate(s='0011001100') == 8",
    6: "assert candidate(s='1100110011') == 10",
    7: "assert candidate(s='000') == 0",
    8: "assert candidate(s='0101010101') == 7",
    9: "assert candidate(s='01') == 1",
    10: "assert candidate(s='101010101') == 7",
    11: "assert candidate(s='10101010101') == 8",
    12: "assert candidate(s='0100') == 4",
    13: "assert candidate(s='00000') == 0",
    14: "assert candidate(s='01001001001') == 8",
    15: "assert candidate(s='111') == 3",
    16: "assert candidate(s='001100110011001100110011001100110011001100110011') == 28",
    17: "assert candidate(s='000000000000000000000') == 0",
    18: "assert candidate(s='000000111111000000111111000000111111000000111111') == 36",
    19: "assert candidate(s='100000100000100000100000100000100000100000100000') == 18",
    20: "assert candidate(s='0011001100110011001100110011001100110011001100110011001100110011') == 36",
    21: "assert candidate(s='11001100110011001100110011001100110011001100110011001100110011001100') == 38",
    22: "assert candidate(s='1111100000111110000011111000001111100000111110000011111000001111100000') == 45",
    23: "assert candidate(s='00011001100110011001100110011001100110011001100110011001100110011001100') == 39",
    24: "assert candidate(s='0100100100100100100100100100100100100100100100100100100100100100100100100') == 28",
    25: "assert candidate(s='100100100100100100100100100100100100100100100100100100100100100100100100') == 28",
    26: "assert candidate(s='01010101010101010101010101010101010101010101010101010101') == 30",
    27: "assert candidate(s='11100111001110011100111') == 19",
    28: "assert candidate(s='10101010101010101010101010101010101010101010') == 24",
    29: "assert candidate(s='10101010101010101010101010101010101010101010101010101010101') == 32",
    30: "assert candidate(s='001001001001001001001001001001001001001001001001001001001001001') == 25",
    31: "assert candidate(s='111111111111111111111111111111111111111111111111') == 48",
    32: "assert candidate(s='11111111111111111111111111111111111111111111111111111111') == 56",
    33: "assert candidate(s='111000100110011001100110011001100110011001100110') == 29",
    34: "assert candidate(s='101010101010101010101010101010101010101010101010') == 26",
    35: "assert candidate(s='000111000111000111000111000111000111000111000111000111000') == 33",
    36: "assert candidate(s='1111111111111111111111111111111111111111111111111111111111110') == 60",
    37: "assert candidate(s='1000001000001000001000001') == 15",
    38: "assert candidate(s='111000111000111000111000111000111000111000111000111000111000111') == 39",
    39: "assert candidate(s='010101010101010101010') == 12",
    40: "assert candidate(s='1000100010001000100010001000100010001000100010001') == 19",
    41: "assert candidate(s='010100101001010010100101001') == 14",
    42: "assert candidate(s='0101010101010101010101010101010101010101010101010101010101') == 31",
    43: "assert candidate(s='010101010101010101010101010101010101010101010101') == 26",
    44: "assert candidate(s='000000000000000000000000000000000000000000000001') == 1",
    45: "assert candidate(s='111000111000111000111000111000111000111000111000111000111000111000') == 39",
    46: "assert candidate(s='010101010101010101010101010101010101010101010101010101010101010101010101') == 38",
    47: "assert candidate(s='11010001110110000100110110001001110110011011000110110') == 33",
    48: "assert candidate(s='01110111011101110111011101110111011101110111011101110111') == 44",
    49: "assert candidate(s='1111000011110000111100001111') == 24",
    50: "assert candidate(s='000111000111000111000111000111000111') == 24",
    51: "assert candidate(s='1000001000001000001000001000001000001000001000001') == 19",
    52: "assert candidate(s='11110000111100001111000011110000111100001111000011110000111100001111') == 44",
    53: "assert candidate(s='0000011111000001111100000111110000011111000001111100000111110000011111') == 45",
    54: "assert candidate(s='001001001001001001001001001001001001001001001001001001') == 22",
    55: "assert candidate(s='01001001001001001001001001001001001001001001001001001001001001') == 25",
    56: "assert candidate(s='111111111111111111111111111111111111111111111110') == 47",
    57: "assert candidate(s='10000010001000001000001000001000001000001000001000001000001') == 21",
    58: "assert candidate(s='00111000111000111000111000111000111000111000111000111000111000111000') == 39",
    59: "assert candidate(s='110001100011000110001100011000110001100011000110001100011000110001100011') == 36",
    60: "assert candidate(s='1000000000000000000000000000000000000000000000000000000000001') == 2",
    61: "assert candidate(s='0101010101010101010101010101010101010101010101010101010101010101') == 34",
    62: "assert candidate(s='01010101010101010101010101010101010101010101') == 24",
    63: "assert candidate(s='011001100110011001100110011001100110011001100110') == 28",
    64: "assert candidate(s='110000010001001000010000001') == 17",
    65: "assert candidate(s='1001001001001001001001001001001001001001001001001001001001001001001') == 27",
    66: "assert candidate(s='11111110000011111100000000011111111111111100000011111111') == 51",
    67: "assert candidate(s='01000100010001000100010001000100010001') == 16",
    68: "assert candidate(s='11111111111111111111111111111111111111111111111111111111111111111111111') == 71",
    69: "assert candidate(s='111000111000111000111000111000111000111000111000111000111') == 36",
    70: "assert candidate(s='110011001100110011001100110011001100110011001100') == 28",
    71: "assert candidate(s='00001111000011110000111100001111000011110000111100001111000011110000') == 40",
    72: "assert candidate(s='101010101010101010101') == 13",
    73: "assert candidate(s='111111000000111111000000111111000000111111') == 36",
    74: "assert candidate(s='111111111111111111111') == 21",
    75: "assert candidate(s='01100110011001100110011001100110011001100110011001100110011001100') == 36",
    76: "assert candidate(s='00100000100000100000100000100') == 15",
    77: "assert candidate(s='0011001100110011001100110011001100110011001100110011001100110011001100') == 38",
    78: "assert candidate(s='00100100100100100100100100100100100100100100100100100100100100100') == 25",
    79: "assert candidate(s='1010101010101010101010101010101010101010101010101010101010101010') == 34",
    80: "assert candidate(s='00000000000000000000000000000000000000000000000000000000') == 0",
    81: "assert candidate(s='111111111111111111111111111111111111111111111111111111') == 54",
    82: "assert candidate(s='00001111000011110000111100001111') == 24",
    83: "assert candidate(s='101010101010101010101010101010101010101010101010101010101010101010101010') == 38",
    84: "assert candidate(s='11001100110011001100110011001100110011') == 24",
    85: "assert candidate(s='000000000000000000000000000000000000000000000000') == 0",
    86: "assert candidate(s='0000000000000000000000000000000000000000000000000000000000000000000000') == 0",
    87: "assert candidate(s='111000111000111000111') == 18",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
