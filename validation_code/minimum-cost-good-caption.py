"""
Validation for LeetCode problem: minimum-cost-good-caption (question 3441, Hard)

Usage:
    python3 minimum-cost-good-caption.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

from harness import run_validation

ENTRY_POINT = 'Solution().minCostGoodCaption'

# imports and helpers the solution runs with (from the CSV "prompt" column)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"

# 80 test cases, one assert each (from the CSV "test" column)
TESTS = [
    "assert candidate(caption='cdcd') == 'cccc'",
    "assert candidate(caption='xyz') == 'yyy'",
    "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 'aaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzz'",
    "assert candidate(caption='aabbbccc') == 'bbbbbccc'",
    "assert candidate(caption='abcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyy'",
    "assert candidate(caption='cccccc') == 'cccccc'",
    "assert candidate(caption='abcdefg') == 'bbbbfff'",
    "assert candidate(caption='aaabbbccc') == 'aaabbbccc'",
    "assert candidate(caption='aaa') == 'aaa'",
    "assert candidate(caption='aabbaa') == 'aaaaaa'",
    "assert candidate(caption='abca') == 'aaaa'",
    "assert candidate(caption='aabbcc') == 'aaaccc'",
    "assert candidate(caption='zzz') == 'zzz'",
    "assert candidate(caption='zzzzzzzzz') == 'zzzzzzzzz'",
    "assert candidate(caption='abacaba') == 'aaaaaaa'",
    "assert candidate(caption='aaabbb') == 'aaabbb'",
    "assert candidate(caption='aca') == 'aaa'",
    "assert candidate(caption='bc') == ''",
    "assert candidate(caption='abcabcabc') == 'aaaabbbbb'",
    "assert candidate(caption='cccbbbaaaa') == 'cccbbbaaaa'",
    "assert candidate(caption='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyy'",
    "assert candidate(caption='abcdefabcfedcba') == 'bbbeeebbbeeebbb'",
    "assert candidate(caption='bcdfghjklmnpqrstvwxyzbcdfghjklmnpqrstvwxyz') == 'cccgggkkknnnrrrvvvyyycccgggkkknnnrrrvvvyyy'",
    "assert candidate(caption='abcdcba') == 'bbbbbbb'",
    "assert candidate(caption='aaaaabbbbbcccccc') == 'aaaaabbbbbcccccc'",
    "assert candidate(caption='abcdabcdabcd') == 'bbbbbbcccccc'",
    "assert candidate(caption='qweqweqwe') == 'qqqqqeeee'",
    "assert candidate(caption='abcabcabcabcabcabcabcabc') == 'aaaabbbbbaaaabbbbbbbbbbb'",
    "assert candidate(caption='mnopqrstuvw') == 'nnnnrrrrvvv'",
    "assert candidate(caption='aaaabbbaaaa') == 'aaaabbbaaaa'",
    "assert candidate(caption='zzzyzzyzz') == 'zzzzzzzzz'",
    "assert candidate(caption='mnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrsmnopqrs') == 'nnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrrnnnnrrr'",
    "assert candidate(caption='abcdefghijklmnopqrstuvwxyzyxwvutsrqponmlkjihgfedcba') == 'bbbeeehhhkkknnnqqqtttwwwyyywwwtttqqqnnnkkkhhheeebbb'",
    "assert candidate(caption='mnopqr') == 'nnnqqq'",
    "assert candidate(caption='aaaabbbbcccc') == 'aaaabbbbcccc'",
    "assert candidate(caption='aaabbbccccddddeeeeffff') == 'aaabbbccccddddeeeeffff'",
    "assert candidate(caption='aaaabbaaa') == 'aaabbbaaa'",
    "assert candidate(caption='xyzxyzxyz') == 'xxxxyyyyy'",
    "assert candidate(caption='abcdeedcba') == 'bbbddddbbb'",
    "assert candidate(caption='zyxzyxzyxzyxzyx') == 'yyyyyxxxxyyyyyy'",
    "assert candidate(caption='aaaazzzzzzzzzzzz') == 'aaaazzzzzzzzzzzz'",
    "assert candidate(caption='xyzzzzzzzzzzzzzyx') == 'yyyzzzzzzzzzzzyyy'",
    "assert candidate(caption='aabbaabbaabb') == 'aaaaaabbbbbb'",
    "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    "assert candidate(caption='aabbccddeeff') == 'aaacccdddfff'",
    "assert candidate(caption='abcdefghi') == 'bbbeeehhh'",
    "assert candidate(caption='aaaabbbbccccdddd') == 'aaaabbbbccccdddd'",
    "assert candidate(caption='mnopqrs') == 'nnnnrrr'",
    "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    "assert candidate(caption='ababababab') == 'aaaaaaabbb'",
    "assert candidate(caption='yzabcyzabcyzabc') == 'yyycccbbbyyybbb'",
    "assert candidate(caption='zzzzzzyyy') == 'zzzzzzyyy'",
    "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    "assert candidate(caption='zyxwvutsrqponmlkjihgfedcba') == 'xxxxttttqqqnnnkkkhhheeebbb'",
    "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzz') == 'aaaacccceeeggghhhjjjkkkmmmnnnpppqqqssstttvvvwwwyyyzzz'",
    "assert candidate(caption='mnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuvmnopqrstuv') == 'nnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuunnnnrrruuu'",
    "assert candidate(caption='aaazzz') == 'aaazzz'",
    "assert candidate(caption='fedcbazyxwvutsrqponmlkjihgfedcba') == 'eeebbbxxxxttttqqqnnnkkkhhheeebbb'",
    "assert candidate(caption='abcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdef') == 'bbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeeebbbeee'",
    "assert candidate(caption='aabbaabbcc') == 'aaaaaaaccc'",
    "assert candidate(caption='xyzyxzyxzyxzyx') == 'yyyyxxxxyyyyyy'",
    "assert candidate(caption='abcdefghijk') == 'bbbbffffjjj'",
    "assert candidate(caption='zzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzz'",
    "assert candidate(caption='zzzzzyyyy') == 'zzzzzyyyy'",
    "assert candidate(caption='zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz') == 'zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz'",
    "assert candidate(caption='xyzzxyzzxyzz') == 'yyyyyyzzzzzz'",
    "assert candidate(caption='xyzabc') == 'yyybbb'",
    "assert candidate(caption='aabccccaaa') == 'aaaccccaaa'",
    "assert candidate(caption='aaaaaaaaaaa') == 'aaaaaaaaaaa'",
    "assert candidate(caption='mnopqrstu') == 'nnnqqqttt'",
    "assert candidate(caption='aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnooooppppqqqqrrrrssssttttuuuuvvvvwwwwxxxxyyyyzzzz') == 'aaaabbbbccccddddeeeeffffgggghhhhiiiijjjjkkkkllllmmmmnnnnooooppppqqqqrrrrssssttttuuuuvvvvwwwwxxxxyyyyzzzz'",
    "assert candidate(caption='abcdefgabcdefgabcdefg') == 'bbbbfffbbbbfffbbbbfff'",
    "assert candidate(caption='zzzzzyyyyy') == 'zzzzzyyyyy'",
    "assert candidate(caption='abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz') == 'bbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyybbbbffffjjjmmmpppsssvvvyyy'",
    "assert candidate(caption='mnopqrsmnopqrs') == 'nnnnrrrnnnnrrr'",
    "assert candidate(caption='aabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzzaabbccddeeffgghhiijjkkllmmnnooppqqrrssttuuvvwwxxyyzz') == 'aaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzzaaaaccceeefffhhhiiikkklllnnnoooqqqrrrtttuuuwwwxxxzzz'",
    "assert candidate(caption='zzzzz') == 'zzzzz'",
    "assert candidate(caption='zzzzzzzzzzzzaaa') == 'zzzzzzzzzzzzaaa'",
    "assert candidate(caption='zzzaaa') == 'zzzaaa'",
    "assert candidate(caption='abcdabcde') == 'bbbbbbddd'",
]

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
