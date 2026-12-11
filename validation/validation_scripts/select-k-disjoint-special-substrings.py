"""
Validation for LeetCode problem: select-k-disjoint-special-substrings (question 3458, Medium)

Usage:
    python3 select-k-disjoint-special-substrings.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxSubstringLength'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 95 of the CSV's 95 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(s='single', k=0) == True",
    1: "assert candidate(s='abeabe', k=0) == True",
    2: "assert candidate(s='cdefdc', k=3) == False",
    3: "assert candidate(s='abacabadabacaba', k=3) == False",
    4: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', k=2) == True",
    5: "assert candidate(s='abcdbaefab', k=2) == True",
    6: "assert candidate(s='unique', k=6) == False",
    7: "assert candidate(s='xyzzxyzz', k=1) == False",
    8: "assert candidate(s='abcdefghijklmnopqrstuvwxyz', k=26) == True",
    9: "assert candidate(s='repeatedletters', k=3) == True",
    10: "assert candidate(s='mississippi', k=1) == True",
    11: "assert candidate(s='aaaaabbbbccccdddddeeeeeffffffggggghhhhhh', k=6) == True",
    12: "assert candidate(s='abcdefgabcdefgabcdefg', k=3) == False",
    13: "assert candidate(s='abcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefg', k=7) == False",
    14: "assert candidate(s='alphabet', k=0) == True",
    15: "assert candidate(s='xyzxyzxyzxyz', k=1) == False",
    16: "assert candidate(s='xyzxyzxyzxyzxyzxyzxyzxyz', k=2) == False",
    17: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzz', k=0) == True",
    18: "assert candidate(s='abcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefg', k=7) == False",
    19: "assert candidate(s='specialsubstringsspecialsubstring', k=1) == False",
    20: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', k=13) == True",
    21: "assert candidate(s='mnopqrstuvwxyzabcdefghijkl', k=13) == True",
    22: "assert candidate(s='banana', k=2) == True",
    23: "assert candidate(s='thisisanexamplestringwithnospacetospare', k=0) == True",
    24: "assert candidate(s='uniquecharactersaregreat', k=5) == True",
    25: "assert candidate(s='mnopqrspomn', k=1) == True",
    26: "assert candidate(s='zzzzzzzzzzzzzzzzzzzz', k=0) == True",
    27: "assert candidate(s='xyzxyzxyzxyzxyz', k=5) == False",
    28: "assert candidate(s='verylongstringwithvariouscharactersvariouscharactersvariouscharacters', k=5) == False",
    29: "assert candidate(s='qwertyuiopasdfghjklzxcvbnmqwerty', k=10) == True",
    30: "assert candidate(s='mississippi', k=2) == True",
    31: "assert candidate(s='qwertypoiuytrewqasdfghjklzxcvbnmasdfghjklzxcvbnm', k=5) == True",
    32: "assert candidate(s='abcdefghijklmnopqrstuvwxyza', k=26) == False",
    33: "assert candidate(s='pppppppppppppppppppp', k=1) == False",
    34: "assert candidate(s='abcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdef', k=20) == False",
    35: "assert candidate(s='mnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopq', k=10) == False",
    36: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', k=26) == True",
    37: "assert candidate(s='xyzxyzxyzxyzxyzxyzxyzxyzxyzxyz', k=1) == False",
    38: "assert candidate(s='abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd', k=4) == False",
    39: "assert candidate(s='uniquecharactershere', k=3) == True",
    40: "assert candidate(s='thisisaverylongstringwithuniquecharacters', k=15) == False",
    41: "assert candidate(s='abcabcabcabcabcabcabcabcabcabcabc', k=10) == False",
    42: "assert candidate(s='verylongstringwithsomeuniquecharsandmanyrepeatsababababab', k=4) == True",
    43: "assert candidate(s='abcdeabcdeabcde', k=5) == False",
    44: "assert candidate(s='abacabadabacaba', k=2) == False",
    45: "assert candidate(s='abcdef', k=0) == True",
    46: "assert candidate(s='abracadabra', k=3) == False",
    47: "assert candidate(s='abcdeabcdeabcdeabcdeabcdeabcdeabcdeabcde', k=5) == False",
    48: "assert candidate(s='abcabcabc', k=3) == False",
    49: "assert candidate(s='abcabcabcabcabcabcabcabc', k=3) == False",
    50: "assert candidate(s='abcdabcdabcdabcdabcdabcd', k=12) == False",
    51: "assert candidate(s='abcdefghijabcdefghijabcdefghijabcdefghij', k=5) == False",
    52: "assert candidate(s='abacabadabacabadabacabad', k=1) == False",
    53: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', k=10) == True",
    54: "assert candidate(s='abcabcabcabcabcabc', k=1) == False",
    55: "assert candidate(s='aabbccddeeffgg', k=7) == True",
    56: "assert candidate(s='aaaaabbbbccccdddd', k=4) == True",
    57: "assert candidate(s='abacabadabacabad', k=4) == False",
    58: "assert candidate(s='onlyoneuniquecharx', k=1) == True",
    59: "assert candidate(s='abcdefghijklimnopqrstuvwxyz', k=25) == True",
    60: "assert candidate(s='aabbaaccdd', k=2) == True",
    61: "assert candidate(s='aaaabbbbccccdddd', k=2) == True",
    62: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', k=1) == False",
    63: "assert candidate(s='abcdefgabcdefg', k=7) == False",
    64: "assert candidate(s='thisisaverylongstringwithnoseparatespecialsubstrings', k=0) == True",
    65: "assert candidate(s='abcdabcdabcdabcdabcdabcdabcdabcd', k=4) == False",
    66: "assert candidate(s='abababababababab', k=1) == False",
    67: "assert candidate(s='aaabbbcccdddeeefffggghhhiiiijjjkkklllmmmnnnooopppqqqrrrssstttuuuvvvwwwxxxyyyzzz', k=13) == True",
    68: "assert candidate(s='abcdefg', k=3) == True",
    69: "assert candidate(s='thisisaverylongstringwithsomeuniquerandomcharacters', k=8) == False",
    70: "assert candidate(s='abacabadabacaba', k=1) == True",
    71: "assert candidate(s='aaabbbccc', k=3) == True",
    72: "assert candidate(s='nooverlapstring', k=0) == True",
    73: "assert candidate(s='aaaaabbbbbcccccdddddeeeeee', k=5) == True",
    74: "assert candidate(s='abacabadaba', k=3) == False",
    75: "assert candidate(s='abacabadabacabadabacabadabacabadabacabadabacabadabacabadabacabad', k=3) == False",
    76: "assert candidate(s='abababababababababab', k=10) == False",
    77: "assert candidate(s='abacabadabacabad', k=3) == False",
    78: "assert candidate(s='abcabcabcabcabcabcabcabc', k=1) == False",
    79: "assert candidate(s='abcdabcdabcdabcdabcd', k=4) == False",
    80: "assert candidate(s='abcdefghiabcdefghij', k=5) == False",
    81: "assert candidate(s='mnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrs', k=13) == False",
    82: "assert candidate(s='abcdefghijabcdefghijabcdefghij', k=9) == False",
    83: "assert candidate(s='abcdabcdabcdabcdabcdabcdabcd', k=4) == False",
    84: "assert candidate(s='zzzyyyxxxwwwvvvuuutttsssrqqppoonnmmlkkkjjjiiihhhgggfffeeedddcccbbaaa', k=13) == True",
    85: "assert candidate(s='abcdabcdabcdabcdabcdabcd', k=3) == False",
    86: "assert candidate(s='mnopqrspqomn', k=6) == False",
    87: "assert candidate(s='xyxyxyxyxyxyxy', k=1) == False",
    88: "assert candidate(s='uniquelettersarehere', k=10) == False",
    89: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', k=0) == True",
    90: "assert candidate(s='abcdabcdeabcdefabcdefgabcdefgabcdef', k=5) == False",
    91: "assert candidate(s='hellotherehellothere', k=3) == False",
    92: "assert candidate(s='thisisaverylongstringwithrepeatedcharactersaaaaaaaaa', k=5) == True",
    93: "assert candidate(s='abcdefgabcdefgabcdefgabcdefgabcdefg', k=7) == False",
    94: "assert candidate(s='zyxwvutsrqponmlkjihgfedcba', k=26) == True",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
