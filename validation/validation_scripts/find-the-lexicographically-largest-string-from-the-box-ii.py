"""
Validation for LeetCode problem: find-the-lexicographically-largest-string-from-the-box-ii (question 3406, Hard)

Usage:
    python3 find-the-lexicographically-largest-string-from-the-box-ii.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().answerString'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 83 of the CSV's 85 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [40, 62]
TESTS = {
    0: "assert candidate(word='aabbcc', numFriends=2) == 'cc'",
    1: "assert candidate(word='aabbccddeeff', numFriends=3) == 'ff'",
    2: "assert candidate(word='zzzzzzzzz', numFriends=5) == 'zzzzz'",
    3: "assert candidate(word='zyxwvutsrqponmlkjihgfedcba', numFriends=5) == 'zyxwvutsrqponmlkjihgfe'",
    4: "assert candidate(word='abcdefg', numFriends=3) == 'g'",
    5: "assert candidate(word='aabbccddeeff', numFriends=6) == 'ff'",
    6: "assert candidate(word='gggg', numFriends=4) == 'g'",
    7: "assert candidate(word='zyxwvutsrqponmlkjihgfedcba', numFriends=26) == 'z'",
    8: "assert candidate(word='aabbccddeeffgghhiijj', numFriends=5) == 'jj'",
    9: "assert candidate(word='abcdef', numFriends=3) == 'f'",
    10: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=10) == 'zz'",
    11: "assert candidate(word='abcde', numFriends=3) == 'e'",
    12: "assert candidate(word='zxywvutsrqponmlkjihgfedcba', numFriends=5) == 'zxywvutsrqponmlkjihgfe'",
    13: "assert candidate(word='dbca', numFriends=2) == 'dbc'",
    14: "assert candidate(word='mississippi', numFriends=4) == 'ssissipp'",
    15: "assert candidate(word='zzzzyyyxxxwwvvuuttssrrqqppoonnmmllkkjjiihhggffeeddccbbaaaa', numFriends=15) == 'zzzzyyyxxxwwvvuuttssrrqqppoonnmmllkkjjiihhgg'",
    16: "assert candidate(word='abcdefghijabcdefghijabcdefghijabcdefghij', numFriends=20) == 'jabcdefghijabcdefghij'",
    17: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzzzzzzzzzzzzzzzzzzz', numFriends=18) == 'zzzzzzzzzzzzzzzzzzzz'",
    18: "assert candidate(word='abcdefghijklmnopqrstuvwxyzzxywvutsrqponmlkjihgfedcba', numFriends=20) == 'zzxywvutsrqponmlkjihgfedcba'",
    19: "assert candidate(word='abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd', numFriends=30) == 'dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdab'",
    20: "assert candidate(word='abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd', numFriends=8) == 'dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd'",
    21: "assert candidate(word='zzzzzyyyyyxxxxxwwwwwvvvvvuuuuuttttssssrrrrqqqqppppooooonnnnmmmm', numFriends=20) == 'zzzzzyyyyyxxxxxwwwwwvvvvvuuuuuttttssssrrrrqq'",
    22: "assert candidate(word='abcdabcdabcdabcdabcdabcdabcdabcd', numFriends=8) == 'dabcdabcdabcdabcdabcdabcd'",
    23: "assert candidate(word='zyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyx', numFriends=7) == 'zyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyx'",
    24: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzzzzzzzzzzzzzzzzzzzzzzzzz', numFriends=25) == 'zzzzzzzzzzzzzzzzzzzzzzzzzz'",
    25: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=20) == 'zz'",
    26: "assert candidate(word='aaaaaabbbbbbbbbbccccccccccccdddddddddddddddddd', numFriends=25) == 'dddddddddddddddddd'",
    27: "assert candidate(word='ascendingorder', numFriends=3) == 'scendingorde'",
    28: "assert candidate(word='xyzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxz', numFriends=30) == 'zyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxzyxz'",
    29: "assert candidate(word='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', numFriends=10) == 'zzzzzzzzzzzzzzzzzzzzzzzzz'",
    30: "assert candidate(word='leetcode', numFriends=2) == 'tcode'",
    31: "assert candidate(word='abcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefgabcdefg', numFriends=20) == 'gabcdefgabcdefgabcdefgabcdefgabcdefga'",
    32: "assert candidate(word='a', numFriends=1) == 'a'",
    33: "assert candidate(word='thisisaverylongwordwithmanycharactersandmultiplesplitcases', numFriends=12) == 'ylongwordwithmanycharactersandmultiplesplitcase'",
    34: "assert candidate(word='qwertyuiopasdfghjklzxcvbnm', numFriends=10) == 'zxcvbnm'",
    35: "assert candidate(word='leetcodeleetcodeleetcode', numFriends=4) == 'tcodeleetcodeleetcode'",
    36: "assert candidate(word='pythonprogramming', numFriends=5) == 'ythonprogramm'",
    37: "assert candidate(word='lexicographical', numFriends=5) == 'xicographic'",
    38: "assert candidate(word='descendingorder', numFriends=3) == 'scendingorder'",
    39: "assert candidate(word='abcdefghijabcdefghijabcdefghijabcdefghijabcdefghij', numFriends=20) == 'jabcdefghijabcdefghijabcdefghij'",
    41: "assert candidate(word='leetcodeisfun', numFriends=5) == 'un'",
    42: "assert candidate(word='abcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd', numFriends=12) == 'dabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcd'",
    43: "assert candidate(word='qwertyuiopasdfghjklzxcvbnm', numFriends=15) == 'zxcvbnm'",
    44: "assert candidate(word='abcdefghijabcdefghij', numFriends=5) == 'jabcdefghij'",
    45: "assert candidate(word='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz', numFriends=13) == 'zabcdefghijklmnopqrstuvwxyz'",
    46: "assert candidate(word='ababababababababababababab', numFriends=7) == 'babababababababababa'",
    47: "assert candidate(word='aaaaaaaaaabbbbbbbbccccccccddddddddeeeeeeefffffff', numFriends=6) == 'fffffff'",
    48: "assert candidate(word='mmmmmnnnnnooooo', numFriends=5) == 'ooooo'",
    49: "assert candidate(word='abacabadabacaba', numFriends=4) == 'dabacaba'",
    50: "assert candidate(word='qwertyuiopasdfghjklzxcvbnm', numFriends=6) == 'zxcvbnm'",
    51: "assert candidate(word='samestartswithsamestart', numFriends=5) == 'withsamestart'",
    52: "assert candidate(word='amazingrace', numFriends=5) == 'zingrac'",
    53: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=26) == 'zz'",
    54: "assert candidate(word='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', numFriends=20) == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    55: "assert candidate(word='aaabbbcccdddeeefffggghhhiiijjjkkklllmmmnnnooopppqqqrrrssstttuuuvvvwwwxxxxyyyyzzzz', numFriends=30) == 'zzzz'",
    56: "assert candidate(word='banana', numFriends=3) == 'nana'",
    57: "assert candidate(word='racecar', numFriends=3) == 'racec'",
    58: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=1) == 'aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz'",
    59: "assert candidate(word='abacabadabacabadabacabad', numFriends=10) == 'dabacabadabacab'",
    60: "assert candidate(word='aabbbcccdddeeefffggghhhiiijjjkkklllmmmnnnooopppqqqrrrssstttuuuvvvwwwwxxxxyyyyzzzz', numFriends=30) == 'zzzz'",
    61: "assert candidate(word='zzzyyxxwwvvuuttssrrqqppoonnmmllkkjjiihhggeeddbbaa', numFriends=15) == 'zzzyyxxwwvvuuttssrrqqppoonnmmllkkjj'",
    63: "assert candidate(word='abababababababababababab', numFriends=7) == 'bababababababababa'",
    64: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=15) == 'zz'",
    65: "assert candidate(word='uniquecharactersonly', numFriends=6) == 'y'",
    66: "assert candidate(word='ababababababababababababab', numFriends=12) == 'bababababababab'",
    67: "assert candidate(word='abcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcde', numFriends=10) == 'eabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcdeabcde'",
    68: "assert candidate(word='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz', numFriends=25) == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    69: "assert candidate(word='aaaaabbbbbccccdddddeeeeefffffggggghhhhiiiii', numFriends=10) == 'iiiii'",
    70: "assert candidate(word='repeatedrepeatedrepeated', numFriends=8) == 'tedrepeatedrepeat'",
    71: "assert candidate(word='aaaaaaaaabbbbbbbbcccccccc', numFriends=9) == 'cccccccc'",
    72: "assert candidate(word='abcdefghijklmnopqrstuvwxyz', numFriends=26) == 'z'",
    73: "assert candidate(word='leetcodelove', numFriends=3) == 've'",
    74: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz', numFriends=25) == 'zz'",
    75: "assert candidate(word='zzzyyyxxxwwvvvuttsrqponmlkjihgfedcba', numFriends=10) == 'zzzyyyxxxwwvvvuttsrqponmlkj'",
    76: "assert candidate(word='qwertyuiopasdfghjklzxcvbnm', numFriends=13) == 'zxcvbnm'",
    77: "assert candidate(word='zyxwvutsrqponmlkjihgfedcba', numFriends=13) == 'zyxwvutsrqponm'",
    78: "assert candidate(word='lemonade', numFriends=2) == 'onade'",
    79: "assert candidate(word='abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc', numFriends=26) == 'cabcabcabcabcabcabcabca'",
    80: "assert candidate(word='ppppqqqqrrrrssssttttuuuuvvvvwwwwwxxxxxyyyyyzzzzz', numFriends=25) == 'zzzzz'",
    81: "assert candidate(word='abacabadabacaba', numFriends=5) == 'dabacaba'",
    82: "assert candidate(word='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzzzzzzzzz', numFriends=15) == 'zzzzzzzzzz'",
    83: "assert candidate(word='abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcba', numFriends=20) == 'zyxwvutsrqponmlkjihgfedcba'",
    84: "assert candidate(word='axbyczdxeyfzgyhzixjykzl', numFriends=5) == 'zl'",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
