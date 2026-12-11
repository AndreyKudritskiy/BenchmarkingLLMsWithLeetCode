"""
Validation for LeetCode problem: apply-substitutions (question 3481, Medium)

Usage:
    python3 apply-substitutions.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().applySubstitutions'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 19 of the CSV's 39 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [0, 9, 11, 14, 15, 18, 20, 23, 24, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 38]
TESTS = {
    1: "assert candidate(replacements=[['M', 'mno'], ['N', 'pqr'], ['O', 'stu'], ['P', '%M%%N%']], text='%M%_%N%_%O%_%P%') == 'mno_pqr_stu_mnopqr'",
    2: "assert candidate(replacements=[['X', 'xyz'], ['Y', 'uvw'], ['Z', '%X%%Y%']], text='%X%_%Y%_%Z%') == 'xyz_uvw_xyzuvw'",
    3: "assert candidate(replacements=[['M', 'mno'], ['N', 'pqr'], ['O', 'stu'], ['P', 'vwx']], text='%M%_%N%_%O%_%P%') == 'mno_pqr_stu_vwx'",
    4: "assert candidate(replacements=[['A', 'abc'], ['B', 'def']], text='%A%_%B%') == 'abc_def'",
    5: "assert candidate(replacements=[['Q', 'qwe'], ['R', 'rty'], ['S', '%Q%%R%'], ['T', '%R%%S%']], text='%Q%_%R%_%S%_%T%') == 'qwe_rty_qwerty_rtyqwerty'",
    6: "assert candidate(replacements=[['X', 'xyz'], ['Y', 'uvw'], ['Z', '%X%_%Y%']], text='%X%_%Y%_%Z%') == 'xyz_uvw_xyz_uvw'",
    7: "assert candidate(replacements=[['Q', 'qwe'], ['R', 'rty'], ['S', 'uiop'], ['T', 'asdf'], ['U', '%Q%%R%']], text='%Q%_%R%_%S%_%T%_%U%') == 'qwe_rty_uiop_asdf_qwerty'",
    8: "assert candidate(replacements=[['A', 'bce'], ['B', 'ace'], ['C', 'abc%B%']], text='%A%_%B%_%C%') == 'bce_ace_abcace'",
    10: "assert candidate(replacements=[['A', 'xy%B%zy'], ['B', 'wv%C%vu'], ['C', 'ut%D%tu'], ['D', 'sr%E%sr'], ['E', 'qp%F%pq'], ['F', 'on%G%no'], ['G', 'ml%H%ml'], ['H', 'lk%I%lk'], ['I', 'ji%J%ji'], ['J', 'hg']], text='%A%_%B%_%C%_%D%_%E%_%F%_%G%_%H%_%I%_%J%') == 'xywvutsrqponmllkjihgjilkmlnopqsrtuvuzy_wvutsrqponmllkjihgjilkmlnopqsrtuvu_utsrqponmllkjihgjilkmlnopqsrtu_srqponmllkjihgjilkmlnopqsr_qponmllkjihgjilkmlnopq_onmllkjihgjilkmlno_mllkjihgjilkml_lkjihgjilk_jihgji_hg'",
    12: "assert candidate(replacements=[['A', 'bcd'], ['B', '%A%%A%'], ['C', '%B%def'], ['D', 'ghi%C%']], text='%A%_%B%_%C%_%D%') == 'bcd_bcdbcd_bcdbcddef_ghibcdbcddef'",
    13: "assert candidate(replacements=[['S', 'stu'], ['T', 'vwx'], ['U', '%S%%T%'], ['V', '%U%%U%'], ['W', '%V%%V%'], ['X', '%W%%W%'], ['Y', '%X%%X%']], text='%S%_%T%_%U%_%V%_%W%_%X%_%Y%') == 'stu_vwx_stuvwx_stuvwxstuvwx_stuvwxstuvwxstuvwxstuvwx_stuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwx_stuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwxstuvwx'",
    16: "assert candidate(replacements=[['E', 'efg'], ['F', 'hij'], ['G', '%E%%F%'], ['H', '%G%%G%'], ['I', '%H%%H%'], ['J', '%I%%I%']], text='%E%_%F%_%G%_%H%_%I%_%J%') == 'efg_hij_efghij_efghijefghij_efghijefghijefghijefghij_efghijefghijefghijefghijefghijefghijefghijefghij'",
    17: "assert candidate(replacements=[['A', 'abc'], ['B', 'def'], ['C', '%A%%B%'], ['D', '%C%%C%']], text='%A%_%B%_%C%_%D%') == 'abc_def_abcdef_abcdefabcdef'",
    19: "assert candidate(replacements=[['L', 'lmn'], ['M', 'nop'], ['N', 'qrs'], ['O', '%L%%M%'], ['P', '%O%%N%'], ['Q', '%P%%P%']], text='%L%_%M%_%N%_%O%_%P%_%Q%') == 'lmn_nop_qrs_lmnnop_lmnnopqrs_lmnnopqrslmnnopqrs'",
    21: "assert candidate(replacements=[['A', 'abc'], ['B', 'def'], ['C', '%A%%B%'], ['D', '%C%%C%'], ['E', '%D%%D%'], ['F', '%E%%E%'], ['G', '%F%%F%']], text='%A%_%B%_%C%_%D%_%E%_%F%_%G%') == 'abc_def_abcdef_abcdefabcdef_abcdefabcdefabcdefabcdef_abcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdef_abcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdefabcdef'",
    22: "assert candidate(replacements=[['P', 'pqr'], ['Q', '%P%_%P%'], ['R', '%Q%_%Q%'], ['S', '%R%_%R%']], text='%P%_%Q%_%R%_%S%') == 'pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr_pqr'",
    25: "assert candidate(replacements=[['M', 'mnop'], ['N', '%O%%P%'], ['O', 'qrst'], ['P', '%Q%%R%'], ['Q', 'uvw'], ['R', 'xyz']], text='%M%_%N%_%O%_%P%_%Q%_%R%') == 'mnop_qrstuvwxyz_qrst_uvwxyz_uvw_xyz'",
    26: "assert candidate(replacements=[['U', 'uvw'], ['V', 'xyz'], ['W', '%U%%V%'], ['X', '%W%%W%'], ['Y', '%X%%X%']], text='%U%_%V%_%W%_%X%_%Y%') == 'uvw_xyz_uvwxyz_uvwxyzuvwxyz_uvwxyzuvwxyzuvwxyzuvwxyz'",
    36: "assert candidate(replacements=[['K', 'klm'], ['L', 'nop'], ['M', 'qrs'], ['N', '%K%%L%'], ['O', '%M%%M%'], ['P', '%N%%O%'], ['Q', '%P%%P%']], text='%K%_%L%_%M%_%N%_%O%_%P%_%Q%') == 'klm_nop_qrs_klmnop_qrsqrs_klmnopqrsqrs_klmnopqrsqrsklmnopqrsqrs'",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
