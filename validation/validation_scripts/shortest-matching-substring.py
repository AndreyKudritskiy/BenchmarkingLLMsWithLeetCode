"""
Validation for LeetCode problem: shortest-matching-substring (question 3455, Hard)

Usage:
    python3 shortest-matching-substring.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().shortestMatchingSubstring'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 52 of the CSV's 53 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [14]
TESTS = {
    0: "assert candidate(s='abcdefg', p='*bcd*fg') == 6",
    1: "assert candidate(s='abcabcabc', p='*bc*bc') == 5",
    2: "assert candidate(s='mississippi', p='mis*si*') == 5",
    3: "assert candidate(s='baccbaadbc', p='cc*baa*adb') == -1",
    4: "assert candidate(s='aaaaa', p='*aaa*') == 3",
    5: "assert candidate(s='xyz', p='*x*z') == -1",
    6: "assert candidate(s='xyxyxyxy', p='xy*xy*') == 4",
    7: "assert candidate(s='abaacbaecebce', p='ba*c*ce') == 8",
    8: "assert candidate(s='aaaaaa', p='a*a*a') == 3",
    9: "assert candidate(s='hellothere', p='he*lo*re') == 10",
    10: "assert candidate(s='a', p='**') == 0",
    11: "assert candidate(s='abcde', p='*c*') == 1",
    12: "assert candidate(s='xyz', p='*z*') == 1",
    13: "assert candidate(s='madlogic', p='*adlogi*') == 6",
    15: "assert candidate(s='mississippi', p='mis*is*ip') == 9",
    16: "assert candidate(s='mississippi', p='*issi*') == 4",
    17: "assert candidate(s='abracadabra', p='*bra*bra') == 10",
    18: "assert candidate(s='aabbccddeeffgg', p='*bbcc*eeff') == 10",
    19: "assert candidate(s='hellohellohello', p='*llohe*llo') == 8",
    20: "assert candidate(s='mississippi', p='*iss*iss') == 6",
    21: "assert candidate(s='aaaaaaabbbb', p='*aaaa*bbb') == 7",
    22: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', p='zz*zz*zz') == 6",
    23: "assert candidate(s='abcdefghijkxyz', p='*def*xyz') == 11",
    24: "assert candidate(s='hellohellohello', p='he*ll*ohello') == 10",
    25: "assert candidate(s='mississippi', p='*issi*ppi') == 7",
    26: "assert candidate(s='abcabcabcabc', p='*abc*abc') == 6",
    27: "assert candidate(s='thisisateststring', p='*test*string') == 10",
    28: "assert candidate(s='mississipi', p='*iss*issi') == 7",
    29: "assert candidate(s='abcdefghijabcdefghijabcdefghij', p='abc*efg*ij') == 10",
    30: "assert candidate(s='racecar', p='*ace*car') == 6",
    31: "assert candidate(s='banana', p='*na*na') == 4",
    32: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', p='aa*bb*cc') == 6",
    33: "assert candidate(s='abcdefghijabcdefghij', p='*def*ghijghij') == -1",
    34: "assert candidate(s='ababababab', p='*aba*aba') == 7",
    35: "assert candidate(s='ababababab', p='ab*a*ab') == 6",
    36: "assert candidate(s='ababababa', p='*aba*aba') == 7",
    37: "assert candidate(s='zzzzzzzzzzz', p='zz*zz*zz') == 6",
    38: "assert candidate(s='abababab', p='*bab*ab') == 5",
    39: "assert candidate(s='aaaaaaaaaa', p='*aaaaa*aa') == 7",
    40: "assert candidate(s='xyxzyzyx', p='*xyz*zyx') == -1",
    41: "assert candidate(s='hellohellohello', p='ello*hello*') == 9",
    42: "assert candidate(s='xyzyzyzyzyz', p='*zyz*zyz') == 7",
    43: "assert candidate(s='abcdeabcde', p='*bcde*bc') == 7",
    44: "assert candidate(s='zzzzyyyxxxwwww', p='*yyy*xxx') == 6",
    45: "assert candidate(s='xylophone', p='*pho*ne') == 5",
    46: "assert candidate(s='abcdefghijklmnopqrstuvwxyz', p='abc*xyz*') == 26",
    47: "assert candidate(s='abcdefghij', p='*def*ghij') == 7",
    48: "assert candidate(s='abcabcabcabcabc', p='*abc*abcabc') == 9",
    49: "assert candidate(s='aabbccddeeff', p='*bbcc*ccdd') == -1",
    50: "assert candidate(s='abcdeabcdeabcde', p='*bcde*bcde') == 9",
    51: "assert candidate(s='mississippi', p='miss*ss*') == 7",
    52: "assert candidate(s='hellohellohello', p='*hello*lo') == 10",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
