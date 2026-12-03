"""
Validation for LeetCode problem: reverse-degree-of-a-string (question 3498, Easy)

Usage:
    python3 reverse-degree-of-a-string.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from harness import run_validation

ENTRY_POINT = 'Solution().reverseDegree'

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"

# 55 test cases, one assert each (from the CSV "test" column)
TESTS = [
    "assert candidate(s='zzzz') == 10",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 15678",
    "assert candidate(s='world') == 230",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyz') == 3276",
    "assert candidate(s='z') == 1",
    "assert candidate(s='degree') == 405",
    "assert candidate(s='abc') == 148",
    "assert candidate(s='reverse') == 403",
    "assert candidate(s='aaa') == 156",
    "assert candidate(s='zzz') == 6",
    "assert candidate(s='zyxwvutsrqponmlkjihgfedcba') == 6201",
    "assert candidate(s='a') == 26",
    "assert candidate(s='zaza') == 160",
    "assert candidate(s='hello') == 228",
    "assert candidate(s='aaabbbccc') == 1107",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzzxywvutsrqponmlkjihgfedcba') == 18602",
    "assert candidate(s='thisisaverylongstringthatweneedtocheck') == 11902",
    "assert candidate(s='abcdefghijabcdefghijabcdefghijabcdefghij') == 17300",
    "assert candidate(s='letsdothisoverandover') == 3275",
    "assert candidate(s='repeatedcharactersss') == 3224",
    "assert candidate(s='complex') == 362",
    "assert candidate(s='abracadabra') == 1453",
    "assert candidate(s='pythonprogramming') == 2314",
    "assert candidate(s='uniquecharacters') == 2168",
    "assert candidate(s='randomstringswithdifferentcharactersareincludedhere') == 22682",
    "assert candidate(s='thisisareallylongstringwithvariouscharacters') == 14440",
    "assert candidate(s='quickbrownfoxjumpsoverthelazydog') == 7059",
    "assert candidate(s='python') == 250",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1711",
    "assert candidate(s='aquickbrownfoxjumpsoverthelazydog') == 7509",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1485",
    "assert candidate(s='abcdabcdabcd') == 1896",
    "assert candidate(s='algorithms') == 724",
    "assert candidate(s='exampletestcase') == 1940",
    "assert candidate(s='reversealphabetcalculationsarefun') == 9042",
    "assert candidate(s='thisisareallylongstringthatweneedtocalculatereversedegree') == 26964",
    "assert candidate(s='qwertypoiasdfghjklzxcvbnm') == 4708",
    "assert candidate(s='abacaxabacax') == 1576",
    "assert candidate(s='loonyspoons') == 684",
    "assert candidate(s='hellothere') == 880",
    "assert candidate(s='thisisareallylongstringwithsomerepeatedcharacters') == 19494",
    "assert candidate(s='pythonisfun') == 832",
    "assert candidate(s='programmingisfun') == 1980",
    "assert candidate(s='qwen') == 136",
    "assert candidate(s='alibabacloud') == 1461",
    "assert candidate(s='reversedegree') == 1634",
    "assert candidate(s='mississippi') == 851",
    "assert candidate(s='testcase') == 611",
    "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 12753",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcba') == 18226",
    "assert candidate(s='programming') == 1068",
    "assert candidate(s='multiplewordstringexample') == 4768",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 1275",
    "assert candidate(s='thequickbrownfoxjumpsoverthelazydog') == 8442",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 406",
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
