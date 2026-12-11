"""
Validation for LeetCode problem: minimum-operations-to-make-array-elements-zero (question 3495, Hard)

Usage:
    python3 minimum-operations-to-make-array-elements-zero.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().minOperations'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 88 of the CSV's 94 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [5, 11, 53, 58, 63, 84]
TESTS = {
    0: 'assert candidate(queries=[[1, 2], [2, 4]]) == 3',
    1: 'assert candidate(queries=[[10, 20], [20, 30], [30, 40]]) == 48',
    2: 'assert candidate(queries=[[1, 1000000000], [500000000, 1000000000]]) == 11071043045',
    3: 'assert candidate(queries=[[1, 100], [100, 1000], [1000, 10000]]) == 32279',
    4: 'assert candidate(queries=[[1, 10], [10, 20]]) == 23',
    6: 'assert candidate(queries=[[1, 1000000000], [1, 1000000000]]) == 14642086074',
    7: 'assert candidate(queries=[[2, 6]]) == 4',
    8: 'assert candidate(queries=[[1, 1000000000], [2, 999999999]]) == 14642086066',
    9: 'assert candidate(queries=[[1, 3], [4, 6], [7, 9]]) == 8',
    10: 'assert candidate(queries=[[1, 1000000], [500000, 1000000]]) == 7325248',
    12: 'assert candidate(queries=[[1, 10], [10, 20], [20, 30]]) == 40',
    13: 'assert candidate(queries=[[1, 500000], [500001, 1000000], [1000001, 1500000], [1500001, 2000000]]) == 10300956',
    14: 'assert candidate(queries=[[1, 10000], [20000, 30000], [40000, 50000], [60000, 70000], [80000, 90000]]) == 199523',
    15: 'assert candidate(queries=[[100000000, 200000000], [200000000, 300000000], [300000000, 400000000], [400000000, 500000000], [500000000, 600000000], [600000000, 700000000], [700000000, 800000000], [800000000, 900000000], [900000000, 1000000000]]) == 6665782343',
    16: 'assert candidate(queries=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50], [6, 60], [7, 70], [8, 80], [9, 90], [10, 100]]) == 751',
    17: 'assert candidate(queries=[[1, 1000000], [1000001, 2000000], [2000001, 3000000]]) == 15800956',
    18: 'assert candidate(queries=[[500000, 750000], [750001, 1000000], [1, 499999]]) == 4825243',
    19: 'assert candidate(queries=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10]]) == 16',
    20: 'assert candidate(queries=[[10, 100], [200, 300], [400, 500], [600, 700], [800, 900]]) == 1136',
    21: 'assert candidate(queries=[[1, 100], [101, 200], [201, 300], [301, 400], [401, 500], [501, 600], [601, 700], [701, 800], [801, 900], [901, 1000]]) == 2333',
    22: 'assert candidate(queries=[[1, 500], [501, 1000], [1001, 1500], [1501, 2000], [2001, 2500], [2501, 3000]]) == 8321',
    23: 'assert candidate(queries=[[1, 1000000000]]) == 7321043037',
    24: 'assert candidate(queries=[[1, 1000], [1000, 2000], [2000, 3000], [3000, 4000], [4000, 5000], [5000, 6000], [6000, 7000], [7000, 8000], [8000, 9000], [9000, 10000]]) == 32305',
    25: 'assert candidate(queries=[[1, 1000000000], [1, 500000000], [500000001, 1000000000]]) == 14642086074',
    26: 'assert candidate(queries=[[1, 333333333], [333333334, 666666666], [666666667, 999999999]]) == 7321043031',
    27: 'assert candidate(queries=[[1, 9], [2, 18], [3, 27], [4, 36], [5, 45], [6, 54], [7, 63], [8, 72], [9, 81], [10, 90]]) == 652',
    28: 'assert candidate(queries=[[2, 3], [3, 5], [5, 7], [7, 9], [9, 11]]) == 13',
    29: 'assert candidate(queries=[[1, 100], [2, 200], [3, 300], [4, 400], [5, 500], [6, 600], [7, 700], [8, 800], [9, 900], [10, 1000]]) == 12146',
    30: 'assert candidate(queries=[[1, 1000], [1001, 2000], [2001, 3000], [3001, 4000], [4001, 5000], [5001, 6000], [6001, 7000], [7001, 8000], [8001, 9000], [9001, 10000]]) == 32274',
    31: 'assert candidate(queries=[[500000000, 750000000], [750000001, 1000000000]]) == 3750000008',
    32: 'assert candidate(queries=[[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13, 14], [15, 16], [17, 18], [19, 20]]) == 22',
    33: 'assert candidate(queries=[[1, 100000], [2, 200000], [3, 300000], [4, 400000], [5, 500000]]) == 6738351',
    34: 'assert candidate(queries=[[1, 10000000], [10000001, 20000000], [20000001, 30000000], [30000001, 40000000]]) == 248815197',
    35: 'assert candidate(queries=[[1, 3], [4, 7], [8, 11], [12, 15], [16, 19], [20, 23], [24, 27], [28, 31], [32, 35], [36, 39], [40, 43], [44, 47], [48, 51], [52, 55], [56, 59], [60, 63], [64, 67], [68, 71], [72, 75], [76, 79], [80, 83], [84, 87], [88, 91], [92, 95], [96, 99]]) == 158',
    36: 'assert candidate(queries=[[1, 10], [20, 30], [30, 40], [40, 50], [50, 60], [60, 70], [70, 80], [80, 90], [90, 100]]) == 163',
    37: 'assert candidate(queries=[[1, 1000000000]]) == 7321043037',
    38: 'assert candidate(queries=[[1, 10], [2, 20], [3, 30], [4, 40], [5, 50], [6, 60], [7, 70], [8, 80], [9, 90], [10, 100]]) == 751',
    39: 'assert candidate(queries=[[500000000, 500000010], [500000010, 500000020], [500000020, 500000030], [500000030, 500000040], [500000040, 500000050]]) == 415',
    40: 'assert candidate(queries=[[1, 500000], [500001, 1000000], [1000001, 1500000], [1500001, 2000000], [2000001, 2500000], [2500001, 3000000], [3000001, 3500000], [3500001, 4000000], [4000001, 4500000], [4500001, 5000000]]) == 27203805',
    41: 'assert candidate(queries=[[1, 31622], [31623, 63245], [63246, 94868], [94869, 126491], [126492, 158114]]) == 667829',
    42: 'assert candidate(queries=[[1, 1000000000], [500000000, 1000000000]]) == 11071043045',
    43: 'assert candidate(queries=[[1, 10], [1, 20], [1, 30], [1, 40], [1, 50], [1, 60], [1, 70], [1, 80], [1, 90], [1, 100]]) == 784',
    44: 'assert candidate(queries=[[100, 200], [200, 300], [300, 400], [400, 500], [500, 600]]) == 1186',
    45: 'assert candidate(queries=[[1, 10], [11, 20], [21, 30], [31, 40], [41, 50], [51, 60], [61, 70], [71, 80], [81, 90], [91, 100]]) == 161',
    46: 'assert candidate(queries=[[1, 100], [200, 250], [350, 400], [550, 600], [750, 800], [950, 1000]]) == 774',
    47: 'assert candidate(queries=[[1, 2], [4, 8], [16, 32], [32, 64], [64, 128], [128, 256], [256, 512], [512, 1024], [1024, 2048], [2048, 4096]]) == 11620',
    48: 'assert candidate(queries=[[1, 9], [9, 81], [81, 729], [729, 6561]]) == 20243',
    49: 'assert candidate(queries=[[1, 10], [2, 9], [3, 8], [4, 7], [5, 6]]) == 28',
    50: 'assert candidate(queries=[[1, 100], [50, 150], [100, 200], [150, 250], [200, 300]]) == 984',
    51: 'assert candidate(queries=[[1, 100000], [200000, 300000], [300000, 400000], [400000, 500000], [500000, 600000]]) == 2375262',
    52: 'assert candidate(queries=[[1, 100], [101, 200], [201, 300], [301, 400], [401, 500]]) == 1083',
    54: 'assert candidate(queries=[[1, 3], [2, 5], [3, 7], [4, 9], [5, 11], [6, 13], [7, 15], [8, 17], [9, 19], [10, 21]]) == 79',
    55: 'assert candidate(queries=[[1, 100], [50, 150], [100, 200], [150, 250], [200, 300], [250, 350], [300, 400], [350, 450], [400, 500], [450, 500]]) == 2121',
    56: 'assert candidate(queries=[[1, 10000], [20000, 30000], [40000, 50000], [60000, 70000], [70000, 80000], [80000, 90000], [90000, 100000]]) == 289533',
    57: 'assert candidate(queries=[[100000000, 200000000], [300000000, 400000000], [500000000, 600000000], [700000000, 800000000], [900000000, 1000000000]]) == 3700000039',
    59: 'assert candidate(queries=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10], [10, 11], [11, 12], [12, 13], [13, 14], [14, 15], [15, 16], [16, 17], [17, 18], [18, 19], [19, 20], [20, 21]]) == 44',
    60: 'assert candidate(queries=[[10, 2000000], [2000000, 3000000], [3000000, 4000000], [4000000, 5000000], [5000000, 6000000]]) == 33203820',
    61: 'assert candidate(queries=[[1, 1000000000], [1000000, 1000000000]]) == 14637260837',
    62: 'assert candidate(queries=[[1, 1000], [1001, 2000], [2001, 3000], [3001, 4000], [4001, 5000]]) == 14774',
    64: 'assert candidate(queries=[[1, 5], [6, 10], [11, 15], [16, 20], [21, 25], [26, 30], [31, 35], [36, 40], [41, 45], [46, 50]]) == 70',
    65: 'assert candidate(queries=[[500000000, 500000010], [500000010, 500000020], [500000020, 500000030], [500000030, 500000040], [500000040, 500000050]]) == 415',
    66: 'assert candidate(queries=[[1, 500000], [250000, 750000], [500000, 1000000], [750000, 1250000]]) == 9919899',
    67: 'assert candidate(queries=[[500, 1000], [1500, 2000], [2500, 3000], [3500, 4000], [4500, 5000]]) == 7516',
    68: 'assert candidate(queries=[[1, 100], [50, 150], [100, 200], [150, 250], [200, 300], [250, 350], [300, 400]]) == 1487',
    69: 'assert candidate(queries=[[100, 200], [150, 250], [200, 300], [250, 350], [300, 400]]) == 1132',
    70: 'assert candidate(queries=[[1, 2], [3, 5], [7, 10], [11, 15], [16, 20]]) == 21',
    71: 'assert candidate(queries=[[1, 200], [50, 150], [100, 300], [250, 400]]) == 1355',
    72: 'assert candidate(queries=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 10]]) == 16',
    73: 'assert candidate(queries=[[1, 2], [3, 6], [7, 10], [11, 14], [15, 18]]) == 19',
    74: 'assert candidate(queries=[[1, 10], [2, 11], [3, 12], [4, 13], [5, 14], [6, 15], [7, 16], [8, 17], [9, 18], [10, 19]]) == 104',
    75: 'assert candidate(queries=[[1, 100], [101, 200], [201, 300], [301, 400], [401, 500], [501, 600], [601, 700], [701, 800], [801, 900], [901, 1000]]) == 2333',
    76: 'assert candidate(queries=[[1, 1000000], [1000001, 2000000], [2000001, 3000000], [3000001, 4000000], [4000001, 5000000]]) == 27203805',
    77: 'assert candidate(queries=[[100, 1000], [200, 2000], [300, 3000], [400, 4000], [500, 5000]]) == 39064',
    78: 'assert candidate(queries=[[100, 200], [200, 300], [300, 400], [400, 500], [500, 600], [600, 700], [700, 800], [800, 900], [900, 1000]]) == 2198',
    79: 'assert candidate(queries=[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]]) == 8',
    80: 'assert candidate(queries=[[1, 3], [2, 4], [3, 5], [4, 6], [5, 7], [6, 8], [7, 9], [8, 10], [9, 11], [10, 12]]) == 28',
    81: 'assert candidate(queries=[[1, 9], [10, 18], [19, 27], [28, 36], [37, 45], [46, 54], [55, 63], [64, 72], [73, 81], [82, 90]]) == 143',
    82: 'assert candidate(queries=[[1, 9], [10, 18], [19, 27], [28, 36], [37, 45], [46, 54], [55, 63], [64, 72], [73, 81], [82, 90], [91, 99]]) == 161',
    83: 'assert candidate(queries=[[1, 1000000000], [500000000, 750000000]]) == 9196043045',
    85: 'assert candidate(queries=[[1, 5], [2, 10], [3, 15], [4, 20], [5, 25], [6, 30], [7, 35], [8, 40], [9, 45], [10, 50]]) == 300',
    86: 'assert candidate(queries=[[1000, 2000], [3000, 4000], [5000, 6000], [7000, 8000], [9000, 10000], [11000, 12000], [13000, 14000], [15000, 16000], [17000, 18000], [19000, 20000]]) == 35026',
    87: 'assert candidate(queries=[[1, 1000], [501, 1500], [1001, 2000], [1501, 2500], [2001, 3000], [2501, 3500]]) == 17060',
    88: 'assert candidate(queries=[[100000000, 150000000], [150000001, 200000000], [200000001, 250000000], [250000001, 300000000]]) == 1415782280',
    89: 'assert candidate(queries=[[100, 200], [200, 300], [300, 400], [400, 500], [500, 600], [600, 700], [700, 800], [800, 900], [900, 1000]]) == 2198',
    90: 'assert candidate(queries=[[1, 3], [4, 6], [7, 9], [10, 12], [13, 15], [16, 18], [19, 21]]) == 24',
    91: 'assert candidate(queries=[[1, 2], [2, 4], [4, 8], [8, 16], [16, 32], [32, 64], [64, 128]]) == 224',
    92: 'assert candidate(queries=[[1, 100], [101, 200], [201, 300], [301, 400], [401, 500]]) == 1083',
    93: 'assert candidate(queries=[[1, 1000000], [2000000, 3000000], [3000000, 4000000], [4000000, 5000000], [5000000, 6000000], [6000000, 7000000], [7000000, 8000000], [8000000, 9000000], [9000000, 10000000]]) == 51728139',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
