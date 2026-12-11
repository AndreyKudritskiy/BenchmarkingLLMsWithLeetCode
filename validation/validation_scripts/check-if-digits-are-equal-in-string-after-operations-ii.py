"""
Validation for LeetCode problem: check-if-digits-are-equal-in-string-after-operations-ii (question 3463, Hard)

Usage:
    python3 check-if-digits-are-equal-in-string-after-operations-ii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().hasSameDigits'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 108 of the CSV's 108 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(s='9876543210') == False",
    1: "assert candidate(s='111') == True",
    2: "assert candidate(s='1234567890') == False",
    3: "assert candidate(s='898989898') == True",
    4: "assert candidate(s='1111111111') == True",
    5: "assert candidate(s='99999') == True",
    6: "assert candidate(s='999999999') == True",
    7: "assert candidate(s='3902') == True",
    8: "assert candidate(s='000000000') == True",
    9: "assert candidate(s='121212121') == True",
    10: "assert candidate(s='11111') == True",
    11: "assert candidate(s='34789') == False",
    12: "assert candidate(s='5555555555') == True",
    13: "assert candidate(s='555555') == True",
    14: "assert candidate(s='1357913579') == False",
    15: "assert candidate(s='1010101010') == True",
    16: "assert candidate(s='0000000000') == True",
    17: "assert candidate(s='909090') == True",
    18: "assert candidate(s='98765') == False",
    19: "assert candidate(s='9999999999') == True",
    20: "assert candidate(s='1212121212') == True",
    21: "assert candidate(s='00000') == True",
    22: "assert candidate(s='2468024680') == False",
    23: "assert candidate(s='555555555') == True",
    24: "assert candidate(s='121212') == True",
    25: "assert candidate(s='123456789') == False",
    26: "assert candidate(s='12121212121212121212') == True",
    27: "assert candidate(s='8642086420') == False",
    28: "assert candidate(s='13579135791357913579') == False",
    29: "assert candidate(s='123123123123123123123123123') == False",
    30: "assert candidate(s='98765432') == False",
    31: "assert candidate(s='44444444444444444444') == True",
    32: "assert candidate(s='1919191919') == True",
    33: "assert candidate(s='54321098765432109876543210') == False",
    34: "assert candidate(s='10101010101010101010101010') == True",
    35: "assert candidate(s='1357924680135792468') == False",
    36: "assert candidate(s='99887766554433221100') == False",
    37: "assert candidate(s='5959595959595959595959595959') == True",
    38: "assert candidate(s='3333333333333') == True",
    39: "assert candidate(s='9988776655443322110099887766') == False",
    40: "assert candidate(s='54321098765432109876') == False",
    41: "assert candidate(s='999000999000999000999000') == False",
    42: "assert candidate(s='101010101010101010101010101010') == True",
    43: "assert candidate(s='86420864208642086420') == False",
    44: "assert candidate(s='123321123321') == True",
    45: "assert candidate(s='555555555555555555') == True",
    46: "assert candidate(s='97531975319753197531') == False",
    47: "assert candidate(s='9080706050') == False",
    48: "assert candidate(s='999888777666555444333222111000') == False",
    49: "assert candidate(s='1234321123432112343211234321') == True",
    50: "assert candidate(s='1122334455') == False",
    51: "assert candidate(s='111222333444555') == True",
    52: "assert candidate(s='82828282828282828282') == True",
    53: "assert candidate(s='88888888888888888888') == True",
    54: "assert candidate(s='00112233445566778899001122') == False",
    55: "assert candidate(s='01234567890123456789') == False",
    56: "assert candidate(s='505050505050505050505050505050') == True",
    57: "assert candidate(s='012345678901234567890123456789') == False",
    58: "assert candidate(s='56789012345678901234567890') == False",
    59: "assert candidate(s='11223344556677889900') == False",
    60: "assert candidate(s='1020304050') == False",
    61: "assert candidate(s='0909090909090909090909090909') == True",
    62: "assert candidate(s='1357924680') == False",
    63: "assert candidate(s='1234567890123') == False",
    64: "assert candidate(s='12345678901234567890') == False",
    65: "assert candidate(s='0246813579') == False",
    66: "assert candidate(s='98765432109876543210') == False",
    67: "assert candidate(s='987654321') == False",
    68: "assert candidate(s='36363636363636363636') == True",
    69: "assert candidate(s='12345678') == False",
    70: "assert candidate(s='59595959595959595959') == True",
    71: "assert candidate(s='111222333444555666777888999') == True",
    72: "assert candidate(s='1010101010101010101010101010') == True",
    73: "assert candidate(s='987987987987987987987987987') == False",
    74: "assert candidate(s='13579246801') == False",
    75: "assert candidate(s='9012345678901234567890123456') == False",
    76: "assert candidate(s='9182736450') == False",
    77: "assert candidate(s='24680246802468024680') == False",
    78: "assert candidate(s='0246802468024680246') == False",
    79: "assert candidate(s='594872631478523690') == False",
    80: "assert candidate(s='19191919191919191919') == True",
    81: "assert candidate(s='9876543210987654321') == False",
    82: "assert candidate(s='9876543210987') == False",
    83: "assert candidate(s='9182736451') == False",
    84: "assert candidate(s='98765432109876') == False",
    85: "assert candidate(s='111222333444555666777888999000') == False",
    86: "assert candidate(s='1111111111111') == True",
    87: "assert candidate(s='90909090909090909090') == True",
    88: "assert candidate(s='0101010101') == True",
    89: "assert candidate(s='1928374655647382910918273645') == False",
    90: "assert candidate(s='111222333444') == False",
    91: "assert candidate(s='5555555555555555555555555555') == True",
    92: "assert candidate(s='121212121212121212') == True",
    93: "assert candidate(s='55555555555555555555') == True",
    94: "assert candidate(s='123321123321123321123321123321') == True",
    95: "assert candidate(s='1212121212121212121212121212') == True",
    96: "assert candidate(s='2222222222222') == True",
    97: "assert candidate(s='50505050505050505050505050') == True",
    98: "assert candidate(s='87654321098765432109876543210') == False",
    99: "assert candidate(s='2468013579') == False",
    100: "assert candidate(s='8080808080') == True",
    101: "assert candidate(s='918273645191827364519182736451') == False",
    102: "assert candidate(s='77777777777777777777') == True",
    103: "assert candidate(s='111222333444555666777888999000111') == False",
    104: "assert candidate(s='30303030303030303030') == True",
    105: "assert candidate(s='99009900990099009900') == False",
    106: "assert candidate(s='09876543210987654321') == False",
    107: "assert candidate(s='10101010101010101010') == True",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
