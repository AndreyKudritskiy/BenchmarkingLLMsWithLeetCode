"""
Validation for LeetCode problem: reschedule-meetings-for-maximum-free-time-i (question 3439, Medium)

Usage:
    python3 reschedule-meetings-for-maximum-free-time-i.py OUTPUT_TEXT_FILE [--runs N] [--timeout SECONDS]
"""

import os
import sys

# harness.py lives in validation/, one folder up from this script
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from harness import run_validation

ENTRY_POINT = 'Solution().maxFreeTime'

# imports and helpers the solution runs with (from the CSV "prompt" column, plus HEADER_FIXES)
HEADER = "import random\nimport functools\nimport collections\nimport string\nimport math\nimport datetime\n\nfrom typing import *\nfrom functools import *\nfrom collections import *\nfrom itertools import *\nfrom heapq import *\nfrom bisect import *\nfrom string import *\nfrom operator import *\nfrom math import *\n\ninf = float('inf')\n\nclass ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef list_node(values: list):\n    if not values:\n        return None\n    head = ListNode(values[0])\n    p = head\n    for val in values[1:]:\n        node = ListNode(val)\n        p.next = node\n        p = node\n    return head\n\ndef is_same_list(p1, p2):\n    if p1 is None and p2 is None:\n        return True\n    if not p1 or not p2:\n        return False\n    return p1.val == p2.val and is_same_list(p1.next, p2.next)\n\nclass TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef tree_node(values: list):\n    if not values:\n        return None\n    root = TreeNode(values[0])\n    i = 1\n    queue = deque()\n    queue.append(root)\n    while queue:\n        node = queue.popleft()\n        if i < len(values) and values[i] is not None:\n            node.left = TreeNode(values[i])\n            queue.append(node.left)\n        i += 1\n        if i < len(values) and values[i] is not None:\n            node.right = TreeNode(values[i])\n            queue.append(node.right)\n        i += 1\n    return root\n\ndef is_same_tree(p, q):\n    if not p and not q:\n        return True\n    elif not p or not q:\n        return False\n    elif p.val != q.val:\n        return False\n    else:\n        return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n\n# restore built-in pow (3-argument modular pow), replaced above by math.pow\nfrom builtins import pow\n"

# 72 of the CSV's 84 test cases, one assert each, keyed by their index in the CSV "test" column.
# Left out because their input breaks the stated constraints (see validation/dropped_tests.csv): [6, 23, 32, 39, 49, 54, 58, 63, 74, 77, 78, 83]
TESTS = {
    0: 'assert candidate(eventTime=15, k=3, startTime=[1, 5, 9], endTime=[3, 7, 12]) == 8',
    1: 'assert candidate(eventTime=10, k=1, startTime=[0, 2, 9], endTime=[1, 4, 10]) == 6',
    2: 'assert candidate(eventTime=5, k=1, startTime=[1, 3], endTime=[2, 5]) == 2',
    3: 'assert candidate(eventTime=10, k=2, startTime=[0, 3, 6], endTime=[2, 5, 8]) == 4',
    4: 'assert candidate(eventTime=5, k=2, startTime=[0, 1, 2, 3, 4], endTime=[1, 2, 3, 4, 5]) == 0',
    5: 'assert candidate(eventTime=8, k=2, startTime=[0, 2, 4], endTime=[1, 3, 5]) == 5',
    7: 'assert candidate(eventTime=15, k=3, startTime=[1, 5, 9, 12], endTime=[3, 7, 11, 14]) == 6',
    8: 'assert candidate(eventTime=8, k=2, startTime=[1, 3, 6], endTime=[2, 5, 7]) == 3',
    9: 'assert candidate(eventTime=15, k=3, startTime=[0, 3, 6, 9], endTime=[2, 5, 8, 12]) == 6',
    10: 'assert candidate(eventTime=15, k=2, startTime=[1, 4, 7, 10], endTime=[2, 5, 8, 12]) == 7',
    11: 'assert candidate(eventTime=20, k=2, startTime=[0, 5, 10], endTime=[2, 8, 15]) == 10',
    12: 'assert candidate(eventTime=15, k=3, startTime=[0, 4, 8, 12], endTime=[2, 6, 10, 14]) == 7',
    13: 'assert candidate(eventTime=100, k=5, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90], endTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 100]) == 30',
    14: 'assert candidate(eventTime=30, k=5, startTime=[1, 6, 11, 16, 21], endTime=[4, 9, 14, 19, 24]) == 15',
    15: 'assert candidate(eventTime=200, k=15, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140], endTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 135, 145]) == 125',
    16: 'assert candidate(eventTime=750, k=20, startTime=[0, 35, 70, 105, 140, 175, 210, 245, 280, 315, 350, 385, 420, 455, 490, 525, 560, 595, 630, 665], endTime=[25, 60, 95, 130, 165, 200, 235, 270, 305, 340, 375, 410, 445, 480, 515, 550, 585, 620, 655, 700]) == 240',
    17: 'assert candidate(eventTime=1000, k=20, startTime=[0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900, 950], endTime=[10, 60, 110, 160, 210, 260, 310, 360, 410, 460, 510, 560, 610, 660, 710, 760, 810, 860, 910, 960]) == 800',
    18: 'assert candidate(eventTime=200, k=3, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190], endTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 135, 145, 155, 165, 175, 185, 200]) == 20',
    19: 'assert candidate(eventTime=100, k=7, startTime=[0, 15, 30, 45, 60, 75, 90], endTime=[10, 25, 40, 55, 70, 85, 100]) == 30',
    20: 'assert candidate(eventTime=1000, k=50, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 360, 380, 400, 420, 440, 460, 480, 500, 520, 540, 560, 580, 600, 620, 640, 660, 680, 700, 720, 740, 760, 780, 800, 820, 840, 860, 880, 900, 920, 940, 960, 980], endTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230, 250, 270, 290, 310, 330, 350, 370, 390, 410, 430, 450, 470, 490, 510, 530, 550, 570, 590, 610, 630, 650, 670, 690, 710, 730, 750, 770, 790, 810, 830, 850, 870, 890, 910, 930, 950, 970, 990]) == 500',
    21: 'assert candidate(eventTime=30, k=5, startTime=[0, 6, 12, 18, 24], endTime=[4, 10, 16, 22, 28]) == 10',
    22: 'assert candidate(eventTime=1000, k=100, startTime=[1, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530, 540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 640, 650, 660, 670, 680, 690, 700, 710, 720, 730, 740, 750, 760, 770, 780, 790, 800, 810, 820, 830, 840, 850, 860, 870, 880, 890, 900, 910, 920, 930, 940, 950, 960, 970, 980, 990], endTime=[9, 18, 28, 38, 48, 58, 68, 78, 88, 98, 108, 118, 128, 138, 148, 158, 168, 178, 188, 198, 208, 218, 228, 238, 248, 258, 268, 278, 288, 298, 308, 318, 328, 338, 348, 358, 368, 378, 388, 398, 408, 418, 428, 438, 448, 458, 468, 478, 488, 498, 508, 518, 528, 538, 548, 558, 568, 578, 588, 598, 608, 618, 628, 638, 648, 658, 668, 678, 688, 698, 708, 718, 728, 738, 748, 758, 768, 778, 788, 798, 808, 818, 828, 838, 848, 858, 868, 878, 888, 898, 908, 918, 928, 938, 948, 958, 968, 978, 988, 998]) == 200',
    24: 'assert candidate(eventTime=200, k=8, startTime=[10, 30, 50, 70, 90, 110, 130, 150], endTime=[20, 40, 60, 80, 100, 120, 140, 160]) == 120',
    25: 'assert candidate(eventTime=400, k=20, startTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230, 250, 270, 290, 310, 330, 350, 370, 390], endTime=[20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 360, 380, 400]) == 200',
    26: 'assert candidate(eventTime=300, k=10, startTime=[0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180, 195, 210, 225, 240, 255, 270, 285], endTime=[15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180, 195, 210, 225, 240, 255, 270, 285, 300]) == 0',
    27: 'assert candidate(eventTime=150, k=7, startTime=[5, 25, 45, 65, 85, 105, 125], endTime=[15, 35, 55, 75, 95, 115, 135]) == 80',
    28: 'assert candidate(eventTime=150, k=5, startTime=[0, 30, 60, 90, 120], endTime=[15, 45, 75, 105, 150]) == 60',
    29: 'assert candidate(eventTime=20, k=3, startTime=[0, 2, 5, 9, 13], endTime=[1, 4, 6, 11, 15]) == 11',
    30: 'assert candidate(eventTime=20, k=3, startTime=[0, 5, 10, 15], endTime=[2, 7, 12, 17]) == 12',
    31: 'assert candidate(eventTime=200, k=5, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180], endTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 200]) == 60',
    33: 'assert candidate(eventTime=50, k=5, startTime=[0, 10, 20, 30, 40], endTime=[5, 15, 25, 35, 45]) == 25',
    34: 'assert candidate(eventTime=100, k=1, startTime=[0, 50], endTime=[10, 60]) == 80',
    35: 'assert candidate(eventTime=500, k=25, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360, 370, 380, 390, 400, 410, 420, 430, 440, 450, 460, 470, 480, 490], endTime=[4, 14, 24, 34, 44, 54, 64, 74, 84, 94, 104, 114, 124, 134, 144, 154, 164, 174, 184, 194, 204, 214, 224, 234, 244, 254, 264, 274, 284, 294, 304, 314, 324, 334, 344, 354, 364, 374, 384, 394, 404, 414, 424, 434, 444, 454, 464, 474, 484, 494]) == 156',
    36: 'assert candidate(eventTime=50, k=4, startTime=[0, 10, 20, 30, 40], endTime=[5, 15, 25, 35, 45]) == 25',
    37: 'assert candidate(eventTime=100, k=20, startTime=[0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95], endTime=[2, 7, 12, 17, 22, 27, 32, 37, 42, 47, 52, 57, 62, 67, 72, 77, 82, 87, 92, 97]) == 60',
    38: 'assert candidate(eventTime=1000, k=30, startTime=[0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360, 390, 420, 450, 480, 510, 540, 570, 600, 630, 660, 690, 720, 750, 780, 810, 840, 870, 900, 930, 960], endTime=[20, 50, 80, 110, 140, 170, 200, 230, 260, 290, 320, 350, 380, 410, 440, 470, 500, 530, 560, 590, 620, 650, 680, 710, 740, 770, 800, 830, 860, 890, 920, 950, 980]) == 320',
    40: 'assert candidate(eventTime=25, k=4, startTime=[1, 6, 11, 16, 21], endTime=[3, 8, 13, 18, 23]) == 14',
    41: 'assert candidate(eventTime=200, k=5, startTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95, 105, 115, 125, 135, 145, 155, 165, 175, 185, 195], endTime=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200]) == 30',
    42: 'assert candidate(eventTime=50, k=5, startTime=[0, 10, 20, 30, 40], endTime=[5, 15, 25, 35, 50]) == 20',
    43: 'assert candidate(eventTime=100, k=3, startTime=[0, 10, 20, 30, 40, 50], endTime=[5, 15, 25, 35, 45, 60]) == 55',
    44: 'assert candidate(eventTime=300, k=15, startTime=[5, 25, 45, 65, 85, 105, 125, 145, 165, 185, 205, 225, 245, 265, 285], endTime=[15, 35, 55, 75, 95, 115, 135, 155, 175, 195, 215, 235, 255, 275, 295]) == 150',
    45: 'assert candidate(eventTime=20, k=3, startTime=[0, 5, 10, 15], endTime=[3, 8, 13, 18]) == 8',
    46: 'assert candidate(eventTime=300, k=10, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280], endTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230, 250, 270, 300]) == 110',
    47: 'assert candidate(eventTime=20, k=3, startTime=[1, 5, 8, 12, 16], endTime=[3, 7, 10, 15, 18]) == 6',
    48: 'assert candidate(eventTime=200, k=8, startTime=[0, 15, 30, 45, 60, 75, 90, 105, 120, 135, 150, 165, 180, 195], endTime=[10, 25, 40, 55, 70, 85, 100, 115, 130, 145, 160, 175, 190, 200]) == 45',
    50: 'assert candidate(eventTime=100, k=10, startTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95], endTime=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 50',
    51: 'assert candidate(eventTime=150, k=5, startTime=[0, 10, 25, 40, 55, 70, 85, 100, 115, 130, 145], endTime=[10, 20, 35, 50, 65, 80, 95, 110, 125, 140, 150]) == 30',
    52: 'assert candidate(eventTime=20, k=3, startTime=[1, 3, 5, 7, 9], endTime=[2, 4, 6, 8, 10]) == 13',
    53: 'assert candidate(eventTime=100, k=10, startTime=[1, 11, 21, 31, 41, 51, 61, 71, 81, 91], endTime=[10, 20, 30, 40, 50, 60, 70, 80, 90, 100]) == 10',
    55: 'assert candidate(eventTime=500, k=25, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 360, 380, 400, 420, 440, 460, 480], endTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230, 250, 270, 290, 310, 330, 350, 370, 390, 410, 430, 450, 470, 500]) == 240',
    56: 'assert candidate(eventTime=100, k=3, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90], endTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == 20',
    57: 'assert candidate(eventTime=100, k=10, startTime=[1, 5, 9, 13, 17, 21, 25, 29, 33, 37, 41, 45, 49, 53, 57, 61, 65, 69, 73, 77, 81, 85, 89, 93, 97], endTime=[4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 96, 100]) == 11',
    59: 'assert candidate(eventTime=200, k=50, startTime=[0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 84, 88, 92, 96, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 140, 144, 148, 152, 156, 160, 164, 168, 172, 176, 180, 184, 188, 192, 196], endTime=[2, 6, 10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50, 54, 58, 62, 66, 70, 74, 78, 82, 86, 90, 94, 98, 102, 106, 110, 114, 118, 122, 126, 130, 134, 138, 142, 146, 150, 154, 158, 162, 166, 170, 174, 178, 182, 186, 190, 194, 198]) == 100',
    60: 'assert candidate(eventTime=80, k=3, startTime=[0, 10, 20, 30, 40, 50, 60, 70], endTime=[10, 20, 30, 40, 50, 60, 70, 80]) == 0',
    61: 'assert candidate(eventTime=300, k=30, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200, 210, 220, 230, 240, 250, 260, 270, 280, 290], endTime=[2, 12, 22, 32, 42, 52, 62, 72, 82, 92, 102, 112, 122, 132, 142, 152, 162, 172, 182, 192, 202, 212, 222, 232, 242, 252, 262, 272, 282, 292]) == 240',
    62: 'assert candidate(eventTime=100, k=5, startTime=[5, 15, 30, 45, 60, 75, 90], endTime=[10, 20, 35, 50, 65, 80, 100]) == 55',
    64: 'assert candidate(eventTime=30, k=5, startTime=[0, 4, 8, 12, 16, 24], endTime=[2, 6, 10, 14, 18, 28]) == 16',
    65: 'assert candidate(eventTime=100, k=20, startTime=[0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95], endTime=[3, 8, 13, 18, 23, 28, 33, 38, 43, 48, 53, 58, 63, 68, 73, 78, 83, 88, 93, 98]) == 40',
    66: 'assert candidate(eventTime=300, k=15, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280], endTime=[15, 35, 55, 75, 95, 115, 135, 155, 175, 195, 215, 235, 255, 275, 300]) == 70',
    67: 'assert candidate(eventTime=75, k=7, startTime=[5, 15, 25, 35, 45, 55, 65], endTime=[10, 20, 30, 40, 50, 60, 70]) == 40',
    68: 'assert candidate(eventTime=100, k=20, startTime=[1, 5, 9, 13, 17, 21, 25, 29, 33, 37, 41, 45, 49, 53, 57, 61, 65, 69, 73, 77], endTime=[3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79]) == 60',
    69: 'assert candidate(eventTime=500, k=10, startTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 190, 210, 230, 250, 270, 290, 310, 330, 350, 370, 390, 410, 430, 450, 470, 490], endTime=[20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240, 260, 280, 300, 320, 340, 360, 380, 400, 420, 440, 460, 480, 500]) == 110',
    70: 'assert candidate(eventTime=80, k=5, startTime=[2, 8, 14, 20, 26, 32, 38, 44, 50, 56], endTime=[6, 12, 18, 24, 30, 36, 42, 48, 54, 60]) == 30',
    71: 'assert candidate(eventTime=100, k=2, startTime=[0, 20, 40, 60, 80], endTime=[10, 30, 50, 70, 100]) == 30',
    72: 'assert candidate(eventTime=1000, k=10, startTime=[0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500, 550, 600, 650, 700, 750, 800, 850, 900, 950], endTime=[25, 75, 125, 175, 225, 275, 325, 375, 425, 475, 525, 575, 625, 675, 725, 775, 825, 875, 925, 1000]) == 275',
    73: 'assert candidate(eventTime=100, k=5, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90], endTime=[2, 12, 22, 32, 42, 52, 62, 72, 82, 92]) == 48',
    75: 'assert candidate(eventTime=400, k=15, startTime=[1, 9, 17, 25, 33, 41, 49, 57, 65, 73, 81, 89, 97, 105, 113, 121, 129, 137, 145, 153, 161, 169, 177, 185, 193, 201, 209, 217, 225, 233, 241, 249, 257, 265, 273, 281, 289, 297, 305, 313, 321, 329, 337, 345, 353, 361, 369, 377, 385, 393], endTime=[8, 16, 24, 32, 40, 48, 56, 64, 72, 80, 88, 96, 104, 112, 120, 128, 136, 144, 152, 160, 168, 176, 184, 192, 200, 208, 216, 224, 232, 240, 248, 256, 264, 272, 280, 288, 296, 304, 312, 320, 328, 336, 344, 352, 360, 368, 376, 384, 392, 400]) == 16',
    76: 'assert candidate(eventTime=100, k=5, startTime=[1, 20, 40, 60, 80], endTime=[10, 30, 50, 70, 90]) == 51',
    79: 'assert candidate(eventTime=5000, k=3, startTime=[0, 200, 400, 600, 800, 1000, 1200, 1400, 1600, 1800, 2000], endTime=[100, 300, 500, 700, 900, 1100, 1300, 1500, 1700, 1900, 2500]) == 2800',
    80: 'assert candidate(eventTime=25, k=2, startTime=[0, 6, 12, 18], endTime=[5, 11, 17, 23]) == 4',
    81: 'assert candidate(eventTime=100, k=5, startTime=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90], endTime=[5, 15, 25, 35, 45, 55, 65, 75, 85, 95]) == 30',
    82: 'assert candidate(eventTime=200, k=10, startTime=[0, 20, 40, 60, 80, 100, 120, 140, 160, 180], endTime=[10, 30, 50, 70, 90, 110, 130, 150, 170, 200]) == 90',
}

if __name__ == "__main__":
    run_validation(HEADER, ENTRY_POINT, TESTS)
