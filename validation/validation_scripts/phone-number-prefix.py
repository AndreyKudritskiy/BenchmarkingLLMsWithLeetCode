"""
Validation for LeetCode problem: phone-number-prefix (question 3491, Easy)

Usage:
    python3 phone-number-prefix.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().phonePrefix'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 95 of the CSV's 97 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [69, 77]
TESTS = {
    0: "assert candidate(numbers=['123', '456', '789', '101112']) == True",
    1: "assert candidate(numbers=['1111', '1112', '1121', '1211', '2111']) == True",
    2: "assert candidate(numbers=['9876543210', '1234567890', '0987654321', '1112223333']) == True",
    3: "assert candidate(numbers=['9', '99', '999', '9999']) == False",
    4: "assert candidate(numbers=['1', '2', '4', '3']) == True",
    5: "assert candidate(numbers=['0', '10', '100', '1000']) == False",
    6: "assert candidate(numbers=['001', '007', '15', '00153']) == False",
    7: "assert candidate(numbers=['11', '22', '1122', '33']) == False",
    8: "assert candidate(numbers=['111', '222', '1111', '333']) == False",
    9: "assert candidate(numbers=['555', '5555', '55555', '555555']) == False",
    10: "assert candidate(numbers=['222', '2222', '22222', '222222']) == False",
    11: "assert candidate(numbers=['12', '23', '34', '45', '56', '67', '78', '89']) == True",
    12: "assert candidate(numbers=['999', '99', '9', '9999']) == False",
    13: "assert candidate(numbers=['0', '00', '000', '0000']) == False",
    14: "assert candidate(numbers=['55', '555', '5555', '55555']) == False",
    15: "assert candidate(numbers=['123', '456', '789', '012']) == True",
    16: "assert candidate(numbers=['123', '456', '789', '101']) == True",
    17: "assert candidate(numbers=['111', '112', '113', '114']) == True",
    18: "assert candidate(numbers=['111', '222', '333', '444', '555', '111222', '222333', '333444', '444555']) == False",
    19: "assert candidate(numbers=['123456', '123', '1234', '12345', '654321']) == False",
    20: "assert candidate(numbers=['55555', '555555', '5555555', '55555555', '555555555', '5555555555', '55555555555', '555555555555']) == False",
    21: "assert candidate(numbers=['777777777777', '77777777777', '7777777777', '777777777', '77777777', '7777777', '777777', '77777', '7777', '777', '77', '7']) == False",
    22: "assert candidate(numbers=['9876543210', '987654321', '98765432', '9876543', '987654', '98765', '9876', '987', '98', '9']) == False",
    23: "assert candidate(numbers=['123456789012345678901234567890', '12345678901234567890123456789', '1234567890123456789012345678', '123456789012345678901234567', '12345678901234567890123456']) == False",
    24: "assert candidate(numbers=['111', '1112', '11122', '111223', '1112233']) == False",
    25: "assert candidate(numbers=['1000', '100', '10', '1', '10000', '100000', '1000000']) == False",
    26: "assert candidate(numbers=['1111', '1112', '1113', '1114', '1115', '1116', '1117', '1118', '1119', '1120', '1121', '1122', '1123', '1124', '1125', '1126', '1127', '1128', '1129', '1130']) == True",
    27: "assert candidate(numbers=['12345', '123', '12', '1', '23456', '2345', '234', '23', '34567', '3456', '345', '34', '45678', '4567', '456', '45', '56789', '5678', '567', '56', '67890', '6789', '678', '67', '78901', '7890', '789', '78', '89012', '8901', '890', '89', '90123', '9012', '901', '90', '01234', '0123', '012', '01', '02345', '0234', '023', '02']) == False",
    28: "assert candidate(numbers=['11001100', '110011', '1100', '11', '1', '110011001100', '1100110']) == False",
    29: "assert candidate(numbers=['00123', '001234', '0012345', '00123456', '001234567']) == False",
    30: "assert candidate(numbers=['121212', '12121', '1212', '121', '12', '1', '121212121212']) == False",
    31: "assert candidate(numbers=['12345678901234567890', '123456789012345678', '1234567890123456', '12345678901234', '1234567890123', '123456789012', '12345678901', '1234567890', '123456789', '12345678', '1234567', '123456', '12345', '1234', '123', '12', '1']) == False",
    32: "assert candidate(numbers=['66666666666666', '6666666666666', '666666666666', '66666666666', '6666666666', '666666666', '66666666', '6666666', '666666', '66666', '6666', '666', '66', '6']) == False",
    33: "assert candidate(numbers=['111', '222', '333', '111222', '222333', '111222333', '333222111']) == False",
    34: "assert candidate(numbers=['123', '4567', '89012', '345678', '9012345', '67890123456']) == True",
    35: "assert candidate(numbers=['987654321', '9876543210', '98765432', '9876543', '987654', '98765', '9876', '987', '98', '9']) == False",
    36: "assert candidate(numbers=['1', '11', '111', '1111', '11111', '111111', '1111111', '11111111', '111111111', '1111111111']) == False",
    37: "assert candidate(numbers=['100', '200', '1000', '2000', '10000', '20000', '100000', '200000', '1000000', '2000000']) == False",
    38: "assert candidate(numbers=['19216801', '192168010', '192168011', '192168012', '192168013']) == False",
    39: "assert candidate(numbers=['1111', '2222', '3333', '4444', '5555', '6666', '7777', '8888', '9999', '0000', '1234567890']) == True",
    40: "assert candidate(numbers=['1234567890', '12345678901', '123456789012', '1234567890123', '12345678901234', '123456789012345', '1234567890123456', '12345678901234567', '123456789012345678', '1234567890123456789', '12345678901234567890', '123456789012345678901', '1234567890123456789012', '12345678901234567890123', '123456789012345678901234', '1234567890123456789012345', '12345678901234567890123456', '123456789012345678901234567', '1234567890123456789012345678', '12345678901234567890123456789', '123456789012345678901234567890', '1234567890123456789012345678901', '12345678901234567890123456789012', '123456789012345678901234567890123', '1234567890123456789012345678901234', '12345678901234567890123456789012345', '123456789012345678901234567890123456', '1234567890123456789012345678901234567', '12345678901234567890123456789012345678', '123456789012345678901234567890123456789', '1234567890123456789012345678901234567890']) == False",
    41: "assert candidate(numbers=['4444444444', '444444444', '44444444', '4444444', '444444', '44444', '4444', '444', '44', '4']) == False",
    42: "assert candidate(numbers=['1111', '1112', '1113', '1114', '1115']) == True",
    43: "assert candidate(numbers=['101', '1012', '10123', '101234', '1012345', '10123456', '101234567', '1012345678', '10123456789', '101234567890', '1012345678901', '10123456789012', '101234567890123', '1012345678901234', '10123456789012345', '101234567890123456', '1012345678901234567', '10123456789012345678', '101234567890123456789', '1012345678901234567890', '10123456789012345678901', '101234567890123456789012', '1012345678901234567890123', '10123456789012345678901234', '101234567890123456789012345', '1012345678901234567890123456', '10123456789012345678901234567', '101234567890123456789012345678', '1012345678901234567890123456789', '10123456789012345678901234567890']) == False",
    44: "assert candidate(numbers=['123456789', '987654321', '123456', '54321', '1234567890', '0123456789', '123', '987', '654321', '9876543210']) == False",
    45: "assert candidate(numbers=['111', '1111', '11111', '11', '111111', '1111111']) == False",
    46: "assert candidate(numbers=['123', '321', '213', '456', '654', '546', '789', '987', '897']) == True",
    47: "assert candidate(numbers=['1234', '4321', '2341', '3412', '2143', '4213', '3214', '3142', '2413', '4123']) == True",
    48: "assert candidate(numbers=['5555', '555', '55', '5', '55555', '555555', '5555555', '55555555', '555555555', '5555555555']) == False",
    49: "assert candidate(numbers=['0000', '00001', '000012', '0000123', '00001234', '000012345']) == False",
    50: "assert candidate(numbers=['987654321', '987654', '98765', '9876', '987', '98', '9', '0123456789', '012345678', '01234567', '0123456', '012345', '01234', '0123', '012', '01', '0']) == False",
    51: "assert candidate(numbers=['987654321', '98765432', '9876543', '987654', '98765', '9876', '987', '98', '9']) == False",
    52: "assert candidate(numbers=['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '11', '22', '33', '44', '55', '66', '77', '88', '99', '00']) == False",
    53: "assert candidate(numbers=['12345', '67890', '123456789', '1234567', '678901234']) == False",
    54: "assert candidate(numbers=['24680', '2468', '246', '24', '2']) == False",
    55: "assert candidate(numbers=['10101', '1010', '101', '10', '1']) == False",
    56: "assert candidate(numbers=['1111111', '2222222', '3333333', '4444444', '5555555', '6666666', '7777777', '8888888', '9999999', '0000000', '11111110', '22222221', '33333332', '44444443', '55555554', '66666665', '77777776', '88888887', '99999998', '00000009', '111111100', '222222211', '333333322', '444444433', '555555544', '666666655', '777777766', '888888877', '999999988', '000000099', '1111111000', '2222222111', '3333333222', '4444444333', '5555555444', '6666666555', '7777777666', '8888888777', '9999999888', '0000000999']) == False",
    57: "assert candidate(numbers=['500', '5000', '50000', '500000', '5000000', '50000000', '500000000']) == False",
    58: "assert candidate(numbers=['123456', '1234567', '123', '12']) == False",
    59: "assert candidate(numbers=['0001', '00010', '000100', '0001000', '00010000']) == False",
    60: "assert candidate(numbers=['1234567890', '123456789', '12345678', '1234567', '123456', '12345', '1234', '123', '12', '1']) == False",
    61: "assert candidate(numbers=['12345', '123', '123456', '1234', '1234567', '12345678', '123456789', '1234567890']) == False",
    62: "assert candidate(numbers=['1234', '2345', '3456', '4567', '5678', '6789', '7890']) == True",
    63: "assert candidate(numbers=['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '1234567890', '9876543210']) == False",
    64: "assert candidate(numbers=['987654321', '98765432', '9876543', '987654', '98765', '9876', '987', '98', '9', '90', '900', '9000', '90000', '900000', '9000000', '90000000', '900000000', '9000000000', '90000000000', '900000000000']) == False",
    65: "assert candidate(numbers=['8675309', '867', '867530', '86', '86753090']) == False",
    66: "assert candidate(numbers=['1234567890', '0987654321', '1111111111', '2222222222']) == True",
    67: "assert candidate(numbers=['22222', '222222', '222', '2222', '2222222', '22222222', '22', '2']) == False",
    68: "assert candidate(numbers=['101', '1010', '10101', '101010', '1010101', '10101010', '101010101', '1010101010']) == False",
    70: "assert candidate(numbers=['123456789', '12345678', '1234567', '123456', '12345', '1234', '123', '12', '1', '10', '100', '1000', '10000', '100000', '1000000', '10000000', '100000000', '1000000000', '10000000000', '100000000000']) == False",
    71: "assert candidate(numbers=['9876543210', '1234567890', '0123456789', '987654321', '87654321', '7654321', '654321', '54321', '4321', '321', '21', '1']) == False",
    72: "assert candidate(numbers=['314159265358979', '314159', '271828182845904', '141421356237309', '235081776354682', '173205080756888']) == False",
    73: "assert candidate(numbers=['1', '2', '3', '4', '5', '6', '7', '8', '9', '0', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26', '27', '28', '29', '30']) == False",
    74: "assert candidate(numbers=['00000', '0000', '000', '00', '0', '11111', '22222', '33333', '44444']) == False",
    75: "assert candidate(numbers=['12345', '123456', '1234567', '12345678', '123456789', '1234567890', '12345678901', '123456789012', '1234567890123', '12345678901234']) == False",
    76: "assert candidate(numbers=['123', '123456', '123456789', '123000', '123456000']) == False",
    78: "assert candidate(numbers=['000000000000000000000000000000', '00000000000000000000000000000', '0000000000000000000000000000', '000000000000000000000000000', '00000000000000000000000000', '0000000000000000000000000', '000000000000000000000000', '00000000000000000000000', '0000000000000000000000', '000000000000000000000']) == False",
    79: "assert candidate(numbers=['100', '1001', '10010', '100100', '1001001', '10010010', '100100100', '1001001001', '10010010010', '100100100100']) == False",
    80: "assert candidate(numbers=['12345', '123450', '1234500', '12345000', '123450000', '1234500000']) == False",
    81: "assert candidate(numbers=['1010101010', '0101010101', '1100110011', '0011001100', '10101010', '01010101', '11001100', '00110011', '101010', '010101', '110011', '001100', '1010', '0101', '1100', '0011', '10', '01', '1', '0']) == False",
    82: "assert candidate(numbers=['1234', '12345', '123456', '1234567', '12345678', '123456789', '1234567890']) == False",
    83: "assert candidate(numbers=['13579', '135791', '1357913', '13579135', '135791357']) == False",
    84: "assert candidate(numbers=['111', '1111', '11111', '111111', '1111111']) == False",
    85: "assert candidate(numbers=['112233', '11223344', '1122334455', '112233445566', '11223344556677']) == False",
    86: "assert candidate(numbers=['11223344', '1122334', '112233', '11223', '1122', '112', '11', '1']) == False",
    87: "assert candidate(numbers=['8654321', '86543210', '86543', '865', '86']) == False",
    88: "assert candidate(numbers=['86420', '8642', '864', '86', '8', '8642086420']) == False",
    89: "assert candidate(numbers=['111', '1111', '11111', '111111', '1111111', '11111111']) == False",
    90: "assert candidate(numbers=['1234567890', '123456789', '12345678', '1234567', '123456']) == False",
    91: "assert candidate(numbers=['1234', '12345', '123456', '123']) == False",
    92: "assert candidate(numbers=['12345', '123', '456', '45678', '7890']) == False",
    93: "assert candidate(numbers=['55555555555', '5555555555', '555555555', '55555555', '5555555', '555555', '55555', '5555', '555', '55', '5']) == False",
    94: "assert candidate(numbers=['0000', '000', '00', '0', '00000']) == False",
    95: "assert candidate(numbers=['222', '22', '2', '2222', '22222']) == False",
    96: "assert candidate(numbers=['1234567890', '0987654321', '12345', '67890', '1122334455']) == False",
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
