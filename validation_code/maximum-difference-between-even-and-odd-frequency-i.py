"""
Validation for LeetCode problem: maximum-difference-between-even-and-odd-frequency-i (question 3442, Easy)

Usage:
    python3 maximum-difference-between-even-and-odd-frequency-i.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from harness import run_validation

ENTRY_POINT = 'Solution().maxDifference'

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"

# 49 test cases, one assert each (from the CSV "test" column)
TESTS = [
    "assert candidate(s='pqrstuvwabcdef') == -inf",
    "assert candidate(s='mnopqrstuvwxyza') == -inf",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyz') == -inf",
    "assert candidate(s='abcdefghi') == -inf",
    "assert candidate(s='abacabadabacaba') == -1",
    "assert candidate(s='aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnoooo') == -4",
    "assert candidate(s='aabbc') == -1",
    "assert candidate(s='aaabbbcccdddeeefffgghhhiiiijjjjkkkkllllmmmmmnnnnooooo') == 3",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzaa') == -inf",
    "assert candidate(s='aabbccdde') == -1",
    "assert candidate(s='aabbccddeeffg') == -1",
    "assert candidate(s='xyzxyzxyz') == -inf",
    "assert candidate(s='aabbbbccccddddeeeefffgghhiiijjjkkklllmmmnnnooopppqqqrrrssstttuuuvvvwww') == 1",
    "assert candidate(s='mmnnnnooooppppqqqqrrrrssssttttuuuuvvvvwwwwxxxxxyyyyzzzz') == 3",
    "assert candidate(s='aabbbccddeeff') == 1",
    "assert candidate(s='abcdefgabcdefg') == -2",
    "assert candidate(s='aaabbbcccdddeeefffggghhhiiijjjkkklllmmmnnnooopppqqqrrrssstttuuuvvvwwwxxxyyyzzz') == -inf",
    "assert candidate(s='zzzzzzzzzzyyyyxxwwvvuuttssrrqqppoonnmmlkkjjiihhggffeeddccbbaa') == -1",
    "assert candidate(s='qqqqwwwweeeerrrrtttt') == -4",
    "assert candidate(s='xyzxyzxyzxyzxyz') == -inf",
    "assert candidate(s='abcabcab') == 1",
    "assert candidate(s='xyzxyzxyzxyz') == -4",
    "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == -2",
    "assert candidate(s='aabbccdd') == -2",
    "assert candidate(s='aabbccddeffgghh') == -1",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == -92",
    "assert candidate(s='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == -50",
    "assert candidate(s='aaaaabbc') == 3",
    "assert candidate(s='qqqqqqqqqqppppppoooollllkkkkjjjjiii') == -1",
    "assert candidate(s='qqqqqqpppppooooonnnnmmmmllllkkkjjjjiiihhhhggggffffffeeeeeeedddddccccbbbba') == 3",
    "assert candidate(s='ppppppqqqqqqrrrrrsssssdddddeeefffccccbbbaaaazzzzzyyyyxxxxwwvvuuttssrrqqpo') == 5",
    "assert candidate(s='nnnnnnnnnnnoooooooooooommllkkjjiihhggffeeddccbaaaaaaaaaaaaaaaaaaaaaaaa') == 9",
    "assert candidate(s='zzzzzzzzzzyyyyyyyyxxxxxxxxwwwwwwvvvvuuuuuutttttssssssrrrrrrqqqqqqppppppooooooo') == 3",
    "assert candidate(s='zzzzzzzzzzzzzzzyyyyyyyxxxxxxwwwwvvvvuuttttssssrrrrqqqqppppoolllkkkjjjiii') == 13",
    "assert candidate(s='pppppooooooonnnnnmmmmllllkkkkjjjjiiihhhhggggffffffeeeeee') == 3",
    "assert candidate(s='aaaaaaaaaabbbbbbbbccccccccdddddddd') == -8",
    "assert candidate(s='ppppoooollllkjjiihhhgggffeeddccba') == 1",
    "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzzz') == -2",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == -43",
    "assert candidate(s='aabbbbbcccccdddddeeeeeffffffffggggggggghhhhhhhiiiiiiijjjjjjjjkkkkkkkkklllllllll') == 7",
    "assert candidate(s='abababababababababababababababababababababababababababababb') == -1",
    "assert candidate(s='mmmmmmmmmllllllllkkkkkkkkjjjjjjiiihhhhggggfffeeeddccba') == 7",
    "assert candidate(s='abcdefghijklmnopqrstuvwxyzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == -51",
    "assert candidate(s='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzzzzzzzzzzzzzzzzzzz') == -2",
    "assert candidate(s='nnnnnnnnnnmmmmmmmmmllllllllllkkkkkkkkkkjjjjjjjjjiiiiiiiii') == -1",
    "assert candidate(s='aabbbccccdddddeeeeeffffffggggghhhhhiiiijjjjkkkkklllllmmmmmnnnnnooooooooo') == 7",
    "assert candidate(s='aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnooooppppqqqqrrrr') == -4",
    "assert candidate(s='zzzzzzzzzyyyyyyyyxxxxxwwwwwvvvvvuuuuuttttssssrrrrqqqqppppooooonnnnmmmm') == 5",
    "assert candidate(s='abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghij') == -inf",
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
