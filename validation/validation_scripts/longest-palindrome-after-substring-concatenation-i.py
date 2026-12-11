"""
Validation for LeetCode problem: longest-palindrome-after-substring-concatenation-i (question 3503, Medium)

Usage:
    python3 longest-palindrome-after-substring-concatenation-i.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().longestPalindrome'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 100 of the CSV's 101 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [32]
TESTS = {
    0: "assert candidate(s='b', t='aaaa') == 4",
    1: "assert candidate(s='hello', t='world') == 3",
    2: "assert candidate(s='different', t='entirely') == 5",
    3: "assert candidate(s='level', t='deified') == 7",
    4: "assert candidate(s='xyza', t='azxy') == 4",
    5: "assert candidate(s='abcabc', t='cbacba') == 12",
    6: "assert candidate(s='race', t='ecar') == 8",
    7: "assert candidate(s='abcde', t='ecdba') == 5",
    8: "assert candidate(s='noon', t='moon') == 7",
    9: "assert candidate(s='race', t='care') == 7",
    10: "assert candidate(s='a', t='a') == 2",
    11: "assert candidate(s='hello', t='olleh') == 10",
    12: "assert candidate(s='abcd', t='dcba') == 8",
    13: "assert candidate(s='xyz', t='zyx') == 6",
    14: "assert candidate(s='same', t='same') == 3",
    15: "assert candidate(s='abc', t='def') == 1",
    16: "assert candidate(s='abac', t='cab') == 6",
    17: "assert candidate(s='ab', t='ba') == 4",
    18: "assert candidate(s='mississippi', t='pip') == 7",
    19: "assert candidate(s='aabbcc', t='ccbbaa') == 12",
    20: "assert candidate(s='rotor', t='rotorrotor') == 15",
    21: "assert candidate(s='xyxyxyxy', t='yxyxyxyx') == 16",
    22: "assert candidate(s='noonracecar', t='racecarnoon') == 22",
    23: "assert candidate(s='aaaaabbbbbaaaa', t='bbbbbaaaaabbbb') == 24",
    24: "assert candidate(s='abcdefg', t='gfedcba') == 14",
    25: "assert candidate(s='step', t='pots') == 5",
    26: "assert candidate(s='madam', t='madame') == 10",
    27: "assert candidate(s='abababab', t='babababa') == 16",
    28: "assert candidate(s='madam', t='madam') == 10",
    29: "assert candidate(s='xyzxyzxyz', t='zyxzyxzyx') == 18",
    30: "assert candidate(s='palindrome', t='emordnilap') == 20",
    31: "assert candidate(s='zyxwvutsrqponmlkjihgfedcba', t='abcdefghijklmnopqrstuvwxyz') == 52",
    33: "assert candidate(s='noonrace', t='carenood') == 7",
    34: "assert candidate(s='abccba', t='abcabc') == 7",
    35: "assert candidate(s='anana', t='ananana') == 11",
    36: "assert candidate(s='xyzzzzxy', t='zzzz') == 9",
    37: "assert candidate(s='madam', t='madamracecar') == 10",
    38: "assert candidate(s='detartrated', t='deified') == 11",
    39: "assert candidate(s='abccba', t='xyzzyx') == 6",
    40: "assert candidate(s='civic', t='reviver') == 7",
    41: "assert candidate(s='abacdfgdcaba', t='abacdfgdcaba') == 11",
    42: "assert candidate(s='abacabadaba', t='babadacaba') == 15",
    43: "assert candidate(s='abba', t='bbaa') == 7",
    44: "assert candidate(s='refer', t='refer') == 10",
    45: "assert candidate(s='aabbccddeeff', t='ffeeddccbaab') == 18",
    46: "assert candidate(s='xyzzyx', t='zyxyzyx') == 9",
    47: "assert candidate(s='abcdabcd', t='dcbaabcd') == 9",
    48: "assert candidate(s='abcba', t='abcba') == 10",
    49: "assert candidate(s='xyx', t='yxyyxyx') == 8",
    50: "assert candidate(s='deified', t='deifiedlevel') == 14",
    51: "assert candidate(s='refer', t='referrefer') == 15",
    52: "assert candidate(s='deified', t='madam') == 7",
    53: "assert candidate(s='longerstring', t='stringlonger') == 3",
    54: "assert candidate(s='testset', t='tset') == 9",
    55: "assert candidate(s='abacaxaba', t='abcdeab') == 5",
    56: "assert candidate(s='xyzabcabc', t='cbabczyx') == 11",
    57: "assert candidate(s='abcdxyz', t='zyxcba') == 7",
    58: "assert candidate(s='noonhighnoon', t='noonlownoon') == 9",
    59: "assert candidate(s='zzzzz', t='yyyyy') == 5",
    60: "assert candidate(s='abcdefghijk', t='zyxwvutsrqp') == 1",
    61: "assert candidate(s='civic', t='refer') == 5",
    62: "assert candidate(s='madamimadam', t='madaminimadam') == 17",
    63: "assert candidate(s='kayak', t='tenet') == 5",
    64: "assert candidate(s='aaabaaa', t='aaaaaaa') == 10",
    65: "assert candidate(s='abccba', t='baccab') == 6",
    66: "assert candidate(s='pqrstu', t='utrspq') == 4",
    67: "assert candidate(s='abcdefghi', t='ihgfedcba') == 18",
    68: "assert candidate(s='abacdfgdcaba', t='bagxacdgadb') == 9",
    69: "assert candidate(s='noonnoon', t='noonnoon') == 16",
    70: "assert candidate(s='abacaba', t='badacab') == 9",
    71: "assert candidate(s='mississippi', t='pississim') == 19",
    72: "assert candidate(s='noonhighnoon', t='noon') == 9",
    73: "assert candidate(s='mnopqrstuv', t='vutsrqponm') == 20",
    74: "assert candidate(s='aabbccddeeffgghhiijjkkll', t='llkkjjiihhggffeeeeddccbaab') == 32",
    75: "assert candidate(s='mnopqr', t='rqponm') == 12",
    76: "assert candidate(s='aaaaaaab', t='bbbaaaaa') == 14",
    77: "assert candidate(s='radar', t='level') == 5",
    78: "assert candidate(s='mississippi', t='ppississimm') == 21",
    79: "assert candidate(s='pqrstu', t='utsrpq') == 8",
    80: "assert candidate(s='racecar', t='carrace') == 9",
    81: "assert candidate(s='abacabadabacaba', t='badacabadacab') == 15",
    82: "assert candidate(s='aaabaaa', t='bbbabb') == 7",
    83: "assert candidate(s='banana', t='ananab') == 12",
    84: "assert candidate(s='noon', t='moonnoon') == 9",
    85: "assert candidate(s='wow', t='wowow') == 7",
    86: "assert candidate(s='aabbccddeeff', t='ffeeddccbbaa') == 24",
    87: "assert candidate(s='abracadabra', t='arbadacarba') == 22",
    88: "assert candidate(s='mom', t='momom') == 7",
    89: "assert candidate(s='abcdefghijklmnopqrstuvwxyz', t='zyxwvutsrqponmlkjihgfedcba') == 52",
    90: "assert candidate(s='ananab', t='banana') == 12",
    91: "assert candidate(s='abcxyz', t='zyxcba') == 12",
    92: "assert candidate(s='abacdfgdcaba', t='abacdgfdcaba') == 24",
    93: "assert candidate(s='racecar', t='civicracecar') == 19",
    94: "assert candidate(s='madam', t='detartrated') == 11",
    95: "assert candidate(s='aaaaaaa', t='bbbbbbb') == 7",
    96: "assert candidate(s='aabaaaabbbaa', t='bbbaaaaabbaa') == 16",
    97: "assert candidate(s='racecar', t='racecar') == 14",
    98: "assert candidate(s='aabbccddeeff', t='ffeeddccbaa') == 18",
    99: "assert candidate(s='pqrstuvwxyz', t='zyxwvutsrqponmlkjihgfedcba') == 22",
    100: "assert candidate(s='rotor', t='rotor') == 10",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
