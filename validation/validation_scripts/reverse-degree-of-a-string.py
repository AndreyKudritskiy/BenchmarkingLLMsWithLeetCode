"""
Validation for LeetCode problem: reverse-degree-of-a-string (question 3498, Easy)

Usage:
    python3 reverse-degree-of-a-string.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().reverseDegree'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 55 of the CSV's 55 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): none
TESTS = {
    0: "assert candidate(s='zzzz') == 10",
    1: "assert candidate(s='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 15678",
    2: "assert candidate(s='world') == 230",
    3: "assert candidate(s='abcdefghijklmnopqrstuvwxyz') == 3276",
    4: "assert candidate(s='z') == 1",
    5: "assert candidate(s='degree') == 405",
    6: "assert candidate(s='abc') == 148",
    7: "assert candidate(s='reverse') == 403",
    8: "assert candidate(s='aaa') == 156",
    9: "assert candidate(s='zzz') == 6",
    10: "assert candidate(s='zyxwvutsrqponmlkjihgfedcba') == 6201",
    11: "assert candidate(s='a') == 26",
    12: "assert candidate(s='zaza') == 160",
    13: "assert candidate(s='hello') == 228",
    14: "assert candidate(s='aaabbbccc') == 1107",
    15: "assert candidate(s='abcdefghijklmnopqrstuvwxyzzxywvutsrqponmlkjihgfedcba') == 18602",
    16: "assert candidate(s='thisisaverylongstringthatweneedtocheck') == 11902",
    17: "assert candidate(s='abcdefghijabcdefghijabcdefghijabcdefghij') == 17300",
    18: "assert candidate(s='letsdothisoverandover') == 3275",
    19: "assert candidate(s='repeatedcharactersss') == 3224",
    20: "assert candidate(s='complex') == 362",
    21: "assert candidate(s='abracadabra') == 1453",
    22: "assert candidate(s='pythonprogramming') == 2314",
    23: "assert candidate(s='uniquecharacters') == 2168",
    24: "assert candidate(s='randomstringswithdifferentcharactersareincludedhere') == 22682",
    25: "assert candidate(s='thisisareallylongstringwithvariouscharacters') == 14440",
    26: "assert candidate(s='quickbrownfoxjumpsoverthelazydog') == 7059",
    27: "assert candidate(s='python') == 250",
    28: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1711",
    29: "assert candidate(s='aquickbrownfoxjumpsoverthelazydog') == 7509",
    30: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1485",
    31: "assert candidate(s='abcdabcdabcd') == 1896",
    32: "assert candidate(s='algorithms') == 724",
    33: "assert candidate(s='exampletestcase') == 1940",
    34: "assert candidate(s='reversealphabetcalculationsarefun') == 9042",
    35: "assert candidate(s='thisisareallylongstringthatweneedtocalculatereversedegree') == 26964",
    36: "assert candidate(s='qwertypoiasdfghjklzxcvbnm') == 4708",
    37: "assert candidate(s='abacaxabacax') == 1576",
    38: "assert candidate(s='loonyspoons') == 684",
    39: "assert candidate(s='hellothere') == 880",
    40: "assert candidate(s='thisisareallylongstringwithsomerepeatedcharacters') == 19494",
    41: "assert candidate(s='pythonisfun') == 832",
    42: "assert candidate(s='programmingisfun') == 1980",
    43: "assert candidate(s='qwen') == 136",
    44: "assert candidate(s='alibabacloud') == 1461",
    45: "assert candidate(s='reversedegree') == 1634",
    46: "assert candidate(s='mississippi') == 851",
    47: "assert candidate(s='testcase') == 611",
    48: "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 12753",
    49: "assert candidate(s='abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcba') == 18226",
    50: "assert candidate(s='programming') == 1068",
    51: "assert candidate(s='multiplewordstringexample') == 4768",
    52: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1275",
    53: "assert candidate(s='thequickbrownfoxjumpsoverthelazydog') == 8442",
    54: "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 406",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
