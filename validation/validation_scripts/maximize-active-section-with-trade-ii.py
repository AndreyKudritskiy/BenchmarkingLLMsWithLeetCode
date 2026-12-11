"""
Validation for LeetCode problem: maximize-active-section-with-trade-ii (question 3501, Hard)

Usage:
    python3 maximize-active-section-with-trade-ii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxActiveSectionsAfterTrade'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 43 of the CSV's 43 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(s='0100', queries=[[0, 3], [0, 2], [1, 3], [2, 3]]) == [4, 3, 1, 1]",
    1: "assert candidate(s='01', queries=[[0, 1]]) == [1]",
    2: "assert candidate(s='01010', queries=[[0, 3], [1, 4], [1, 3]]) == [4, 4, 2]",
    3: "assert candidate(s='1000100', queries=[[1, 5], [0, 6], [0, 4]]) == [6, 7, 2]",
    4: "assert candidate(s='111111111111111111111111111111111111111111111111', queries=[[0, 39], [1, 38], [2, 37], [3, 36], [4, 35], [5, 34], [6, 33], [7, 32], [8, 31], [9, 30]]) == [48, 48, 48, 48, 48, 48, 48, 48, 48, 48]",
    5: "assert candidate(s='11111111111111111', queries=[[0, 16], [1, 15], [2, 14], [5, 11], [3, 12]]) == [17, 17, 17, 17, 17]",
    6: "assert candidate(s='10000000010000000001000000001', queries=[[0, 20], [5, 15], [10, 19]]) == [21, 14, 4]",
    7: "assert candidate(s='000000000000000000000000000000000000000000000000', queries=[[0, 39], [1, 38], [2, 37], [3, 36], [4, 35], [5, 34], [6, 33], [7, 32], [8, 31], [9, 30]]) == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]",
    8: "assert candidate(s='11001100110011001100110011', queries=[[0, 20], [5, 15], [0, 9], [10, 19], [15, 25]]) == [18, 18, 18, 18, 18]",
    9: "assert candidate(s='111100001111000011110000', queries=[[0, 23], [4, 19], [5, 18], [6, 17], [7, 16], [8, 15], [9, 14], [10, 13], [11, 12]]) == [20, 20, 19, 18, 17, 12, 12, 12, 12]",
    10: "assert candidate(s='1001001001001001001001001', queries=[[0, 24], [2, 22], [3, 21], [4, 20], [5, 19], [6, 18], [7, 17], [8, 16], [9, 15], [10, 14], [11, 13]]) == [13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 11]",
    11: "assert candidate(s='00101010101010101010', queries=[[0, 9], [5, 15], [10, 19]]) == [12, 11, 11]",
    12: "assert candidate(s='10101010101010101010101010', queries=[[0, 25], [1, 24], [2, 23], [3, 22], [4, 21]]) == [15, 15, 15, 15, 15]",
    13: "assert candidate(s='101010101010101010101010101010101010101010101010101010101010', queries=[[0, 59], [1, 58], [2, 57], [3, 56], [4, 55], [5, 54], [6, 53], [7, 52], [8, 51], [9, 50]]) == [32, 32, 32, 32, 32, 32, 32, 32, 32, 32]",
    14: "assert candidate(s='111000111000111', queries=[[0, 14], [1, 13], [2, 12], [3, 11], [4, 10]]) == [15, 15, 15, 15, 13]",
    15: "assert candidate(s='000011110000111100001111', queries=[[0, 23], [4, 19], [5, 18], [6, 17], [7, 16], [8, 15], [9, 14], [10, 13], [11, 12]]) == [20, 20, 19, 18, 17, 12, 12, 12, 12]",
    16: "assert candidate(s='111000111000', queries=[[0, 11], [3, 8], [4, 7], [5, 6]]) == [12, 6, 6, 6]",
    17: "assert candidate(s='01010101010101010101010101010101', queries=[[0, 15], [15, 30], [0, 29]]) == [18, 18, 18]",
    18: "assert candidate(s='10101010101010101010', queries=[[0, 19], [1, 18], [2, 17], [3, 16], [4, 15], [5, 14], [6, 13], [7, 12], [8, 11], [9, 10]]) == [12, 12, 12, 12, 12, 12, 12, 12, 12, 10]",
    19: "assert candidate(s='1001001001001001001', queries=[[0, 18], [1, 17], [2, 16], [5, 13], [3, 14]]) == [11, 11, 11, 11, 11]",
    20: "assert candidate(s='11110000111100001111', queries=[[0, 9], [5, 15], [10, 19]]) == [12, 19, 12]",
    21: "assert candidate(s='1010101010', queries=[[0, 9], [1, 8], [2, 7], [3, 6]]) == [7, 7, 7, 7]",
    22: "assert candidate(s='0000011111000001111100000111110000011111', queries=[[0, 9], [10, 19], [20, 29], [30, 39], [0, 39]]) == [20, 20, 20, 20, 30]",
    23: "assert candidate(s='1100001100011110001000000011001', queries=[[5, 15], [2, 20], [0, 30], [10, 25]]) == [16, 19, 22, 22]",
    24: "assert candidate(s='00000100000100000', queries=[[0, 14], [1, 13], [2, 12], [5, 10], [3, 8]]) == [12, 11, 10, 2, 7]",
    25: "assert candidate(s='00000000000000000', queries=[[0, 16], [1, 15], [2, 14], [5, 11], [3, 12]]) == [0, 0, 0, 0, 0]",
    26: "assert candidate(s='0101010101010101010', queries=[[0, 18], [1, 17], [2, 16], [5, 13], [3, 14]]) == [11, 11, 11, 11, 11]",
    27: "assert candidate(s='000100010001000100010001000100010001000100010001000100010001', queries=[[0, 59], [1, 58], [2, 57], [3, 56], [4, 55], [5, 54], [6, 53], [7, 52], [8, 51], [9, 50]]) == [21, 21, 21, 21, 21, 21, 21, 21, 21, 21]",
    28: "assert candidate(s='10101010101010101', queries=[[0, 16], [1, 15], [2, 14], [5, 11], [3, 12]]) == [11, 11, 11, 11, 11]",
    29: "assert candidate(s='0101010101', queries=[[0, 9], [1, 8], [2, 7], [3, 6]]) == [7, 7, 7, 7]",
    30: "assert candidate(s='01010101010101010101010101', queries=[[0, 25], [1, 24], [2, 23], [3, 22], [4, 21]]) == [15, 15, 15, 15, 15]",
    31: "assert candidate(s='1100110011', queries=[[0, 9], [1, 8], [2, 7], [3, 6], [4, 5]]) == [10, 10, 10, 8, 6]",
    32: "assert candidate(s='1001001001', queries=[[0, 9], [1, 8], [2, 7], [3, 6], [4, 5]]) == [8, 8, 7, 4, 4]",
    33: "assert candidate(s='1001001001001001001', queries=[[0, 18], [1, 17], [2, 16], [3, 15], [4, 14]]) == [11, 11, 11, 11, 11]",
    34: "assert candidate(s='0000000000', queries=[[0, 9], [2, 7], [4, 6]]) == [0, 0, 0]",
    35: "assert candidate(s='1111111111', queries=[[0, 9], [2, 7], [4, 6]]) == [10, 10, 10]",
    36: "assert candidate(s='110001100110001', queries=[[0, 14], [1, 13], [2, 12], [5, 10], [3, 8]]) == [12, 12, 12, 7, 11]",
    37: "assert candidate(s='0000011111000001111100000', queries=[[0, 24], [1, 23], [2, 22], [3, 21], [4, 20], [5, 19], [6, 18], [7, 17], [8, 16], [9, 15]]) == [20, 19, 18, 17, 16, 10, 10, 10, 10, 10]",
    38: "assert candidate(s='100100100100100', queries=[[0, 14], [1, 13], [2, 12], [3, 11], [4, 10], [5, 9]]) == [9, 9, 9, 9, 9, 8]",
    39: "assert candidate(s='1001001001001', queries=[[0, 12], [2, 9], [3, 8], [4, 7], [5, 6]]) == [9, 9, 9, 8, 5]",
    40: "assert candidate(s='1000000001', queries=[[1, 8], [0, 9], [2, 7], [3, 6]]) == [2, 2, 2, 2]",
    41: "assert candidate(s='0000011110001110000', queries=[[0, 18], [1, 17], [2, 16], [3, 15], [4, 14], [5, 13]]) == [15, 14, 13, 12, 11, 7]",
    42: "assert candidate(s='00110011001100110', queries=[[0, 16], [1, 15], [2, 14], [5, 11], [3, 12]]) == [12, 12, 12, 11, 12]",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
