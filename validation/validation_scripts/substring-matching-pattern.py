"""
Validation for LeetCode problem: substring-matching-pattern (question 3407, Easy)

Usage:
    python3 substring-matching-pattern.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().hasMatch'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 78 of the CSV's 209 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [0, 1, 10, 13, 14, 15, 16, 18, 19, 21, 22, 26, 27, 28, 29, 30, 31, 37, 38, 39, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52, 53, 54, 55, 57, 58, 59, 61, 62, 63, 66, 67, 68, 71, 74, 75, 76, 77, 78, 82, 83, 85, 86, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 104, 105, 106, 107, 108, 109, 110, 112, 114, 115, 116, 117, 118, 120, 121, 122, 124, 125, 126, 128, 129, 130, 131, 137, 139, 142, 143, 144, 147, 149, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 165, 166, 168, 170, 172, 174, 176, 178, 179, 182, 183, 184, 185, 186, 187, 194, 195, 197, 198, 203, 204, 205, 206, 207, 208]
TESTS = {
    2: "assert candidate(s='luck', p='u*') == True",
    3: "assert candidate(s='xy', p='*') == True",
    4: "assert candidate(s='leetcode', p='ee*e') == True",
    5: "assert candidate(s='testcase', p='te*se') == True",
    6: "assert candidate(s='car', p='c*v') == False",
    7: "assert candidate(s='hello', p='he*o') == True",
    8: "assert candidate(s='a', p='*a') == True",
    9: "assert candidate(s='pattern', p='p*ern') == True",
    11: "assert candidate(s='abcdefghij', p='mnop*abcdefghij') == False",
    12: "assert candidate(s='complexity', p='comple*ty') == True",
    17: "assert candidate(s='abcd', p='a*d') == True",
    20: "assert candidate(s='xylophone', p='xyloph*one') == True",
    23: "assert candidate(s='xylophone', p='xylo*phne') == False",
    24: "assert candidate(s='abcdef', p='ab*ef') == True",
    25: "assert candidate(s='abcdefghi', p='abcdefgh*i') == True",
    32: "assert candidate(s='boundary', p='bound*ry') == True",
    33: "assert candidate(s='abcdefghijk', p='a*bcdefghijk') == True",
    34: "assert candidate(s='aaaaaaa', p='a*a') == True",
    35: "assert candidate(s='xylophone', p='xylo*') == True",
    36: "assert candidate(s='abcdef', p='*') == True",
    40: "assert candidate(s='racecar', p='r*ecar') == True",
    43: "assert candidate(s='xylophone', p='*phone') == True",
    48: "assert candidate(s='xylophone', p='xyloph*') == True",
    56: "assert candidate(s='abcdefghijk', p='abcdefghijk*') == True",
    60: "assert candidate(s='xylophone', p='*') == True",
    64: "assert candidate(s='substring', p='su*ng') == True",
    65: "assert candidate(s='matching', p='ma*tching') == True",
    69: "assert candidate(s='matchmaking', p='ma*ing') == True",
    70: "assert candidate(s='abcdefg', p='*efg') == True",
    72: "assert candidate(s='abcdefghijk', p='abcdefghij*k') == True",
    73: "assert candidate(s='xylophone', p='xy*') == True",
    79: "assert candidate(s='xylophone', p='x*y') == True",
    80: "assert candidate(s='abcdefghij', p='a*ij') == True",
    81: "assert candidate(s='substring', p='*string') == True",
    84: "assert candidate(s='abcdefghij', p='*mnopabcdefghij') == False",
    87: "assert candidate(s='abcdefg', p='abcd*fg') == True",
    101: "assert candidate(s='abcdefghi', p='abc*') == True",
    102: "assert candidate(s='abcd', p='abcd*') == True",
    103: "assert candidate(s='abcdefg', p='*') == True",
    111: "assert candidate(s='xylophone', p='xy*ne') == True",
    113: "assert candidate(s='programminglanguage', p='pro*ing') == True",
    119: "assert candidate(s='recursion', p='rec*ion') == True",
    123: "assert candidate(s='abcdefghi', p='a*ghi') == True",
    127: "assert candidate(s='abcdefghijk', p='*abcdefghijk') == True",
    132: "assert candidate(s='abcdefghij', p='mnopabcdefghij*') == False",
    133: "assert candidate(s='abcdefghij', p='kl*abcdefghij') == False",
    134: "assert candidate(s='abcdefghi', p='*abcdefghi') == True",
    135: "assert candidate(s='abcdefghij', p='*abcdefghij') == True",
    136: "assert candidate(s='banana', p='ba*a') == True",
    138: "assert candidate(s='aaaabaaa', p='a*baaa') == True",
    140: "assert candidate(s='aaaaa', p='*a') == True",
    141: "assert candidate(s='abcdefg', p='*bcdef') == True",
    145: "assert candidate(s='abcd', p='a*') == True",
    146: "assert candidate(s='xylophone', p='*xylophone') == True",
    148: "assert candidate(s='xylophone', p='*one') == True",
    150: "assert candidate(s='abcd', p='*d') == True",
    162: "assert candidate(s='mississippi', p='mis*si') == True",
    163: "assert candidate(s='aaaaa', p='a*') == True",
    164: "assert candidate(s='abcdefghij', p='*') == True",
    167: "assert candidate(s='abcd', p='*abcd') == True",
    169: "assert candidate(s='xylophone', p='xyl*phne') == False",
    171: "assert candidate(s='xylophone', p='xy*o') == True",
    173: "assert candidate(s='programminglanguage', p='pro*ming') == True",
    175: "assert candidate(s='abcdefghij', p='abcdef*ij') == True",
    177: "assert candidate(s='abcdefghij', p='abcdefghij*mnop') == False",
    180: "assert candidate(s='abcdef', p='*f') == True",
    181: "assert candidate(s='abcdefghij', p='abcdefghij*kl') == False",
    188: "assert candidate(s='abacabadabacaba', p='aba*caba') == True",
    189: "assert candidate(s='algorithm', p='algo*rithm') == True",
    190: "assert candidate(s='xylophone', p='xylophone*') == True",
    191: "assert candidate(s='abracadabra', p='ab*bra') == True",
    192: "assert candidate(s='abacaxi', p='a*xi') == True",
    193: "assert candidate(s='abcdef', p='abcdef*') == True",
    196: "assert candidate(s='abcdefg', p='abc*') == True",
    199: "assert candidate(s='abcdef', p='*abcdef') == True",
    200: "assert candidate(s='starburst', p='s*rbust') == False",
    201: "assert candidate(s='abcdef', p='a*') == True",
    202: "assert candidate(s='abcdefghij', p='abcdefghij*') == True",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
