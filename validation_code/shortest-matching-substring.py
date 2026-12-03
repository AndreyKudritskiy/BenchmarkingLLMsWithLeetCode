"""
Validation for LeetCode problem: shortest-matching-substring (question 3455, Hard)

Usage:
    python3 shortest-matching-substring.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from harness import run_validation

ENTRY_POINT = 'Solution().shortestMatchingSubstring'

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"

# 53 test cases, one assert each (from the CSV "test" column)
TESTS = [
    "assert candidate(s='abcdefg', p='*bcd*fg') == 6",
    "assert candidate(s='abcabcabc', p='*bc*bc') == 5",
    "assert candidate(s='mississippi', p='mis*si*') == 5",
    "assert candidate(s='baccbaadbc', p='cc*baa*adb') == -1",
    "assert candidate(s='aaaaa', p='*aaa*') == 3",
    "assert candidate(s='xyz', p='*x*z') == -1",
    "assert candidate(s='xyxyxyxy', p='xy*xy*') == 4",
    "assert candidate(s='abaacbaecebce', p='ba*c*ce') == 8",
    "assert candidate(s='aaaaaa', p='a*a*a') == 3",
    "assert candidate(s='hellothere', p='he*lo*re') == 10",
    "assert candidate(s='a', p='**') == 0",
    "assert candidate(s='abcde', p='*c*') == 1",
    "assert candidate(s='xyz', p='*z*') == 1",
    "assert candidate(s='madlogic', p='*adlogi*') == 6",
    "assert candidate(s='', p='**') == -1",
    "assert candidate(s='mississippi', p='mis*is*ip') == 9",
    "assert candidate(s='mississippi', p='*issi*') == 4",
    "assert candidate(s='abracadabra', p='*bra*bra') == 10",
    "assert candidate(s='aabbccddeeffgg', p='*bbcc*eeff') == 10",
    "assert candidate(s='hellohellohello', p='*llohe*llo') == 8",
    "assert candidate(s='mississippi', p='*iss*iss') == 6",
    "assert candidate(s='aaaaaaabbbb', p='*aaaa*bbb') == 7",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', p='zz*zz*zz') == 6",
    "assert candidate(s='abcdefghijkxyz', p='*def*xyz') == 11",
    "assert candidate(s='hellohellohello', p='he*ll*ohello') == 10",
    "assert candidate(s='mississippi', p='*issi*ppi') == 7",
    "assert candidate(s='abcabcabcabc', p='*abc*abc') == 6",
    "assert candidate(s='thisisateststring', p='*test*string') == 10",
    "assert candidate(s='mississipi', p='*iss*issi') == 7",
    "assert candidate(s='abcdefghijabcdefghijabcdefghij', p='abc*efg*ij') == 10",
    "assert candidate(s='racecar', p='*ace*car') == 6",
    "assert candidate(s='banana', p='*na*na') == 4",
    "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', p='aa*bb*cc') == 6",
    "assert candidate(s='abcdefghijabcdefghij', p='*def*ghijghij') == -1",
    "assert candidate(s='ababababab', p='*aba*aba') == 7",
    "assert candidate(s='ababababab', p='ab*a*ab') == 6",
    "assert candidate(s='ababababa', p='*aba*aba') == 7",
    "assert candidate(s='zzzzzzzzzzz', p='zz*zz*zz') == 6",
    "assert candidate(s='abababab', p='*bab*ab') == 5",
    "assert candidate(s='aaaaaaaaaa', p='*aaaaa*aa') == 7",
    "assert candidate(s='xyxzyzyx', p='*xyz*zyx') == -1",
    "assert candidate(s='hellohellohello', p='ello*hello*') == 9",
    "assert candidate(s='xyzyzyzyzyz', p='*zyz*zyz') == 7",
    "assert candidate(s='abcdeabcde', p='*bcde*bc') == 7",
    "assert candidate(s='zzzzyyyxxxwwww', p='*yyy*xxx') == 6",
    "assert candidate(s='xylophone', p='*pho*ne') == 5",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyz', p='abc*xyz*') == 26",
    "assert candidate(s='abcdefghij', p='*def*ghij') == 7",
    "assert candidate(s='abcabcabcabcabc', p='*abc*abcabc') == 9",
    "assert candidate(s='aabbccddeeff', p='*bbcc*ccdd') == -1",
    "assert candidate(s='abcdeabcdeabcde', p='*bcde*bcde') == 9",
    "assert candidate(s='mississippi', p='miss*ss*') == 7",
    "assert candidate(s='hellohellohello', p='*hello*lo') == 10",
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
