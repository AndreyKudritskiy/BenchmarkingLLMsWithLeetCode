"""
Validation for LeetCode problem: minimum-cost-good-caption (question 3441, Hard)

Usage:
    python3 minimum-cost-good-caption.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minCostGoodCaption'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 80 of the CSV's 80 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(caption='cdcd') == 'cccc'",
    1: "assert candidate(caption='xyz') == 'yyy'",
    2: "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 'aaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzz'",
    3: "assert candidate(caption='aabbbccc') == 'bbbbbccc'",
    4: "assert candidate(caption='abcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyy'",
    5: "assert candidate(caption='cccccc') == 'cccccc'",
    6: "assert candidate(caption='abcdefg') == 'bbbbfff'",
    7: "assert candidate(caption='aaabbbccc') == 'aaabbbccc'",
    8: "assert candidate(caption='aaa') == 'aaa'",
    9: "assert candidate(caption='aabbaa') == 'aaaaaa'",
    10: "assert candidate(caption='abca') == 'aaaa'",
    11: "assert candidate(caption='aabbcc') == 'aaaccc'",
    12: "assert candidate(caption='zzz') == 'zzz'",
    13: "assert candidate(caption='zzzzzzzzz') == 'zzzzzzzzz'",
    14: "assert candidate(caption='abacaba') == 'aaaaaaa'",
    15: "assert candidate(caption='aaabbb') == 'aaabbb'",
    16: "assert candidate(caption='aca') == 'aaa'",
    17: "assert candidate(caption='bc') == ''",
    18: "assert candidate(caption='abcabcabc') == 'aaaabbbbb'",
    19: "assert candidate(caption='cccbbbaaaa') == 'cccbbbaaaa'",
    20: "assert candidate(caption='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyy'",
    21: "assert candidate(caption='abcdefabcfedcba') == 'bbbeeebbbeeebbb'",
    22: "assert candidate(caption='bcdfghjklmnpqrstvwxyzbcdfghjklmnpqrstvwxyz') == 'cccgggkkknnnrrrvvvyyycccgggkkknnnrrrvvvyyy'",
    23: "assert candidate(caption='abcdcba') == 'bbbbbbb'",
    24: "assert candidate(caption='aaaaabbbbbcccccc') == 'aaaaabbbbbcccccc'",
    25: "assert candidate(caption='abcdabcdabcd') == 'bbbbbbcccccc'",
    26: "assert candidate(caption='qweqweqwe') == 'qqqqqeeee'",
    27: "assert candidate(caption='abcabcabcabcabcabcabcabc') == 'aaaabbbbbaaaabbbbbbbbbbb'",
    28: "assert candidate(caption='mnopqrstuvw') == 'nnnnrrrrvvv'",
    29: "assert candidate(caption='aaaabbbaaaa') == 'aaaabbbaaaa'",
    30: "assert candidate(caption='zzzyzzyzz') == 'zzzzzzzzz'",
    31: "assert candidate(caption='mnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrs') == 'nnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrr'",
    32: "assert candidate(caption='abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcba') == 'bbbeeehhhkkknnnqqqtttwwwyyywwwtttqqqnnnkkkhhheeebbb'",
    33: "assert candidate(caption='mnopqr') == 'nnnqqq'",
    34: "assert candidate(caption='aaaabbbbcccc') == 'aaaabbbbcccc'",
    35: "assert candidate(caption='aaabbbccccddddeeeeffff') == 'aaabbbccccddddeeeeffff'",
    36: "assert candidate(caption='aaaabbaaa') == 'aaabbbaaa'",
    37: "assert candidate(caption='xyzxyzxyz') == 'xxxxyyyyy'",
    38: "assert candidate(caption='abcdeedcba') == 'bbbddddbbb'",
    39: "assert candidate(caption='zyxzyxzyxzyxzyx') == 'yyyyyxxxxyyyyyy'",
    40: "assert candidate(caption='aaaazzzzzzzzzzzz') == 'aaaazzzzzzzzzzzz'",
    41: "assert candidate(caption='xyzzzzzzzzzzzzzyx') == 'yyyzzzzzzzzzzzyyy'",
    42: "assert candidate(caption='aabbaabbaabb') == 'aaaaaabbbbbb'",
    43: "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    44: "assert candidate(caption='aabbccddeeff') == 'aaacccdddfff'",
    45: "assert candidate(caption='abcdefghi') == 'bbbeeehhh'",
    46: "assert candidate(caption='aaaabbbbccccdddd') == 'aaaabbbbccccdddd'",
    47: "assert candidate(caption='mnopqrs') == 'nnnnrrr'",
    48: "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    49: "assert candidate(caption='ababababab') == 'aaaaaaabbb'",
    50: "assert candidate(caption='yzabcyzabcyzabc') == 'yyycccbbbyyybbb'",
    51: "assert candidate(caption='zzzzzzyyy') == 'zzzzzzyyy'",
    52: "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    53: "assert candidate(caption='zyxwvutsrqponmlkjihgfedcba') == 'xxxxttttqqqnnnkkkhhheeebbb'",
    54: "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzz') == 'aaaacccceeeggghhhjjjkkkmmmnnnpppqqqssstttvvvwwwyyyzzz'",
    55: "assert candidate(caption='mnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuv') == 'nnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuu'",
    56: "assert candidate(caption='aaazzz') == 'aaazzz'",
    57: "assert candidate(caption='fedcbazyxwvutsrqponmlkjihgfedcba') == 'eeebbbxxxxttttqqqnnnkkkhhheeebbb'",
    58: "assert candidate(caption='abcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdef') == 'bbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeee'",
    59: "assert candidate(caption='aabbaabbcc') == 'aaaaaaaccc'",
    60: "assert candidate(caption='xyzyxzyxzyxzyx') == 'yyyyxxxxyyyyyy'",
    61: "assert candidate(caption='abcdefghijk') == 'bbbbffffjjj'",
    62: "assert candidate(caption='zzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzz'",
    63: "assert candidate(caption='zzzzzyyyy') == 'zzzzzyyyy'",
    64: "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    65: "assert candidate(caption='xyzzxyzzxyzz') == 'yyyyyyzzzzzz'",
    66: "assert candidate(caption='xyzabc') == 'yyybbb'",
    67: "assert candidate(caption='aabccccaaa') == 'aaaccccaaa'",
    68: "assert candidate(caption='aaaaaaaaaaa') == 'aaaaaaaaaaa'",
    69: "assert candidate(caption='mnopqrstu') == 'nnnqqqttt'",
    70: "assert candidate(caption='aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnooooppppqqqqrrrrssssttttuuuuvvvvwwwwxxxxyyyyzzzz') == 'aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnooooppppqqqqrrrrssssttttuuuuvvvvwwwwxxxxyyyyzzzz'",
    71: "assert candidate(caption='abcdefgabcdefgabcdefg') == 'bbbbfffbbbbfffbbbbfff'",
    72: "assert candidate(caption='zzzzzyyyyy') == 'zzzzzyyyyy'",
    73: "assert candidate(caption='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyy'",
    74: "assert candidate(caption='mnopqrsmnopqrs') == 'nnnnrrrnnnnrrr'",
    75: "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzaabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 'aaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzzaaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzz'",
    76: "assert candidate(caption='zzzzz') == 'zzzzz'",
    77: "assert candidate(caption='zzzzzzzzzzzzaaa') == 'zzzzzzzzzzzzaaa'",
    78: "assert candidate(caption='zzzaaa') == 'zzzaaa'",
    79: "assert candidate(caption='abcdabcde') == 'bbbbbbddd'",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
