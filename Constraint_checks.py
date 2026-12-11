"""
Input constraints of every problem in data/LeetCode_Sample_Data.csv, as stated in its "Constraints:" section.
Validation_builder.py uses this to drop test cases whose input breaks a stated constraint: the models were
told those inputs cannot happen, so failing them says nothing about the answer.

broken_constraints(task_id, inputs) -> list of what the input breaks (empty list = valid input).
`inputs` are the keyword arguments of one test call, e.g. {"nums": [1, 2], "k": 3}.

Note: the CSV lost the superscripts of the statements, so "109" there means 10^9, "105" 10^5, "5 * 104" 5*10^4.
"""

import re
from collections import Counter

LOWER = set("abcdefghijklmnopqrstuvwxyz")
DIGITS = set("0123456789")


# --- small helpers: each returns a list of broken constraints (empty if fine) ---

def in_range(value, low, high, name):
    return [] if low <= value <= high else [f"{name}={value} outside [{low}, {high}]"]


def length(items, low, high, name):
    return in_range(len(items), low, high, f"len({name})")


def values(items, low, high, name):
    bad = [v for v in items if not low <= v <= high]
    return [f"{name} has {len(bad)} values outside [{low}, {high}], e.g. {bad[0]}"] if bad else []


def only_chars(text, allowed, name):
    bad = sorted(set(text) - set(allowed))
    return [f"{name} contains {bad[:8]}"] if bad else []


def rule(ok, message):
    return [] if ok else [message]


def flat(grid):
    return [v for row in grid for v in row]


def grid_shape(grid, low, high, name):
    return (length(grid, low, high, name) + rule(len({len(row) for row in grid}) == 1, f"{name} is not rectangular")
            + (length(grid[0], low, high, f"{name}[0]") if grid else []))


def same_length(a, b, name):
    return rule(len(a) == len(b), f"{name} lengths differ ({len(a)} vs {len(b)})")


def valid_tree(edges, nums):
    """longest-special-path(-ii): n = len(nums), edges = [u, v, length], must form a tree."""
    n = len(nums)
    broken = in_range(n, 2, 5 * 10**4, "n") + values(nums, 0, 5 * 10**4, "nums")
    broken += rule(len(edges) == n - 1, f"len(edges)={len(edges)} != n - 1 = {n - 1}")
    parent = list(range(n))

    def root(a):
        while parent[a] != a:
            a = parent[a]
        return a

    for u, v, edge_length in edges:
        broken += in_range(edge_length, 1, 1000, "edge length")
        if not (0 <= u < n and 0 <= v < n):
            return broken + [f"edge {[u, v]} has a node outside [0, n - 1]"]
        if root(u) == root(v):
            return broken + ["edges contain a cycle (not a tree)"]
        parent[root(u)] = root(v)
    return broken + rule(len({root(i) for i in range(n)}) == 1, "edges are not connected (not a tree)")


def separate_squares(squares, max_area):
    broken = length(squares, 1, 5 * 10**4, "squares")
    for x, y, side in squares:
        broken += in_range(x, 0, 10**9, "x") + in_range(y, 0, 10**9, "y") + in_range(side, 1, 10**9, "side length")
        broken += rule(all(isinstance(v, int) for v in (x, y, side)), f"square {[x, y, side]} is not all integers")
    return broken + rule(sum(side * side for _, _, side in squares) <= max_area, f"total area > {max_area:.0e}")


def meetings(eventTime, startTime, endTime):
    """reschedule-meetings-for-maximum-free-time(-i/-ii)"""
    broken = in_range(eventTime, 1, 10**9, "eventTime") + in_range(len(startTime), 2, 10**5, "n")
    broken += same_length(startTime, endTime, "startTime/endTime")
    broken += rule(all(0 <= s < e <= eventTime for s, e in zip(startTime, endTime)),
                   "a meeting breaks 0 <= startTime[i] < endTime[i] <= eventTime")
    broken += rule(all(endTime[i] <= startTime[i + 1] for i in range(len(startTime) - 1)),
                   "meetings overlap or are not sorted (endTime[i] <= startTime[i + 1])")
    return broken


# --- problems with guarantees that need more than a range check ---

def even_odd_frequency_i(s):
    counts = Counter(s).values()
    return (length(s, 3, 100, "s") + only_chars(s, LOWER, "s")
            + rule(any(c % 2 for c in counts) and any(c % 2 == 0 for c in counts),
                   "guarantee broken: s has no character with odd frequency and one with even frequency"))


def even_odd_frequency_ii(s, k):
    broken = length(s, 3, 3 * 10**4, "s") + only_chars(s, "01234", "s") + in_range(k, 1, len(s), "k")
    if broken:
        return broken
    # guarantee: some substring of length >= k has a character with odd frequency and one with even,
    # non-zero frequency (example 3 of the statement shows the even one must appear)
    for start in range(len(s)):
        counts = [0] * 5
        for end in range(start, len(s)):
            counts[int(s[end])] += 1
            if end - start + 1 >= k and any(c % 2 for c in counts) and any(c and c % 2 == 0 for c in counts):
                return []
    return ["guarantee broken: no substring of length >= k has an odd- and a (non-zero) even-frequency character"]


def points_on_square(side, points, k):
    return (in_range(side, 1, 10**9, "side") + length(points, 4, min(4 * side, 15 * 10**3), "points")
            + in_range(k, 4, min(25, len(points)), "k")
            + rule(all(0 <= x <= side and 0 <= y <= side and (x in (0, side) or y in (0, side)) for x, y in points),
                   "a point is not on the boundary of the square")
            + rule(len({tuple(p) for p in points}) == len(points), "points are not unique"))


def shortest_supersequences(words):
    return (length(words, 1, 256, "words") + rule(all(len(w) == 2 for w in words), "a word is not of length 2")
            + only_chars("".join(words), LOWER, "words")
            + rule(len(set("".join(words))) <= 16, f"{len(set(''.join(words)))} unique letters (at most 16)")
            + rule(len(set(words)) == len(words), "words are not unique"))


def apply_substitutions(replacements, text):
    keys = [key for key, _ in replacements]
    broken = length(replacements, 1, 10, "replacements") + rule(len(set(keys)) == len(keys), "keys are not unique")
    for key, value in replacements:
        broken += rule(len(key) == 1 and key.isupper(), f"key {key!r} is not one uppercase letter")
        broken += rule(1 <= len(value) <= 8, f"value {value!r} is not 1-8 characters")
        broken += rule(all(p in keys for p in re.findall(r"%(.*?)%", value)), f"value {value!r} uses an unknown key")
    broken += rule(len(text) == 4 * len(replacements) - 1, f"len(text)={len(text)} != 4 * len(replacements) - 1")
    broken += rule(all(len(t) == 3 and t[0] == t[2] == "%" and t[1] in keys for t in text.split("_")),
                   "text is not placeholders separated by '_'")
    # no cyclic dependencies between keys
    uses = {key: re.findall(r"%(.)%", value) for key, value in replacements}
    done, active = set(), set()

    def cyclic(key):
        if key in active:
            return True
        if key in done or key not in uses:
            return False
        active.add(key)
        found = any(cyclic(other) for other in uses[key])
        active.discard(key)
        done.add(key)
        return found

    return broken + rule(not any(cyclic(key) for key in uses), "cyclic dependency between keys")


def count_mentions(numberOfUsers, events):
    broken = in_range(numberOfUsers, 1, 100, "numberOfUsers") + length(events, 1, 100, "events")
    for kind, time, detail in events:
        broken += rule(kind in ("MESSAGE", "OFFLINE"), f"event type {kind!r}") + in_range(int(time), 1, 10**5, "timestamp")
        if kind == "MESSAGE":
            tokens = detail.split()
            broken += in_range(len(tokens), 1, 100, "mentions in a message")
            broken += rule(all(t in ("ALL", "HERE") or (t[:2] == "id" and t[2:].isdigit() and int(t[2:]) < numberOfUsers)
                               for t in tokens), f"mention string {detail!r} has an invalid token")
        else:
            broken += in_range(int(detail), 0, numberOfUsers - 1, "offline user id")
    # guarantee: a user going OFFLINE is online at that time (offline lasts 60; status changes come first)
    online_again_at = Counter()
    for kind, time, detail in sorted(events, key=lambda e: (int(e[1]), e[0] == "MESSAGE")):
        if kind == "OFFLINE":
            if online_again_at[detail] > int(time):
                return broken + [f"guarantee broken: user {detail} goes OFFLINE at {time} while already offline"]
            online_again_at[detail] = int(time) + 60
    return broken


# --- every problem: task_id -> check(**inputs) ---

CHECKS = {
    "minimum-cost-to-reach-every-position": lambda cost:
        length(cost, 1, 100, "cost") + values(cost, 1, 100, "cost"),
    "maximum-containers-on-a-ship": lambda n, w, maxWeight:
        in_range(n, 1, 1000, "n") + in_range(w, 1, 1000, "w") + in_range(maxWeight, 1, 10**9, "maxWeight"),
    "reverse-degree-of-a-string": lambda s:
        length(s, 1, 1000, "s") + only_chars(s, LOWER, "s"),
    "maximum-unique-subarray-sum-after-deletion": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, -100, 100, "nums"),
    "phone-number-prefix": lambda numbers:
        length(numbers, 2, 50, "numbers") + rule(all(1 <= len(x) <= 50 for x in numbers), "a number is not 1-50 digits")
        + only_chars("".join(numbers), DIGITS, "numbers"),
    "fruits-into-baskets-ii": lambda fruits, baskets:
        length(fruits, 1, 100, "fruits") + same_length(fruits, baskets, "fruits/baskets")
        + values(fruits + baskets, 1, 1000, "fruits/baskets"),
    "unique-3-digit-even-numbers": lambda digits:
        length(digits, 3, 10, "digits") + values(digits, 0, 9, "digits"),
    "find-the-largest-almost-missing-integer": lambda nums, k:
        length(nums, 1, 50, "nums") + values(nums, 0, 50, "nums") + in_range(k, 1, len(nums), "k"),
    "check-if-digits-are-equal-in-string-after-operations-i": lambda s:
        length(s, 3, 100, "s") + only_chars(s, DIGITS, "s"),
    "transform-array-by-parity": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, 1, 1000, "nums"),
    "find-special-substring-of-length-k": lambda s, k:
        length(s, 1, 100, "s") + in_range(k, 1, len(s), "k") + only_chars(s, LOWER, "s"),
    "maximum-students-on-a-single-bench": lambda students:
        length(students, 0, 100, "students") + values(flat(students), 1, 100, "student_id/bench_id"),
    "sum-of-good-numbers": lambda nums, k:
        length(nums, 2, 100, "nums") + values(nums, 1, 1000, "nums") + in_range(k, 1, len(nums) // 2, "k"),
    "maximum-difference-between-even-and-odd-frequency-i": even_odd_frequency_i,
    "count-partitions-with-even-sum-difference": lambda nums:
        length(nums, 2, 100, "nums") + values(nums, 1, 100, "nums"),
    "find-valid-pair-of-adjacent-digits-in-string": lambda s:
        length(s, 2, 100, "s") + only_chars(s, "123456789", "s"),
    "sum-of-variable-length-subarrays": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, 1, 1000, "nums"),
    "zigzag-grid-traversal-with-skip": lambda grid:
        grid_shape(grid, 2, 50, "grid") + values(flat(grid), 1, 2500, "grid"),
    "maximum-difference-between-adjacent-elements-in-a-circular-array": lambda nums:
        length(nums, 2, 100, "nums") + values(nums, -100, 100, "nums"),
    "maximum-subarray-with-equal-products": lambda nums:
        length(nums, 2, 100, "nums") + values(nums, 1, 10, "nums"),
    "minimum-operations-to-make-columns-strictly-increasing": lambda grid:
        grid_shape(grid, 1, 50, "grid") + values(flat(grid), 0, 2499, "grid"),
    "substring-matching-pattern": lambda s, p:
        length(s, 1, 50, "s") + length(p, 1, 50, "p") + only_chars(s, LOWER, "s") + only_chars(p, LOWER | {"*"}, "p")
        + rule(p.count("*") == 1, f"p has {p.count('*')} '*' (exactly one allowed)"),
    "minimum-number-of-operations-to-make-elements-in-array-distinct": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, 1, 100, "nums"),
    "button-with-longest-push-time": lambda events:
        length(events, 1, 1000, "events") + values(flat(events), 1, 10**5, "index/time")
        + rule(all(a[1] <= b[1] for a, b in zip(events, events[1:])), "events are not sorted by time"),
    "count-subarrays-of-length-three-with-a-condition": lambda nums:
        length(nums, 3, 100, "nums") + values(nums, -100, 100, "nums"),
    "transformed-array": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, -100, 100, "nums"),
    "smallest-number-with-all-set-bits": lambda n:
        in_range(n, 1, 1000, "n"),
    "minimum-operations-to-make-array-values-equal-to-k": lambda nums, k:
        length(nums, 1, 100, "nums") + values(nums, 1, 100, "nums") + in_range(k, 1, 100, "k"),
    "minimum-positive-sum-subarray": lambda nums, l, r:
        length(nums, 1, 100, "nums") + values(nums, -1000, 1000, "nums")
        + rule(1 <= l <= r <= len(nums), f"1 <= l <= r <= len(nums) broken (l={l}, r={r})"),
    "make-array-elements-equal-to-zero": lambda nums:
        length(nums, 1, 100, "nums") + values(nums, 0, 100, "nums") + rule(0 in nums, "guarantee broken: no zero in nums"),
    "longest-palindrome-after-substring-concatenation-ii": lambda s, t:
        length(s, 1, 1000, "s") + length(t, 1, 1000, "t") + only_chars(s + t, LOWER, "s/t"),
    "minimum-operations-to-make-elements-within-k-subarrays-equal": lambda nums, x, k:
        length(nums, 2, 10**5, "nums") + values(nums, -10**6, 10**6, "nums") + in_range(x, 2, len(nums), "x")
        + in_range(k, 1, 15, "k") + in_range(k * x, 2, len(nums), "k * x"),
    "minimum-operations-to-make-array-elements-zero": lambda queries:
        length(queries, 1, 10**5, "queries") + rule(all(1 <= l < r <= 10**9 for l, r in queries), "a query breaks 1 <= l < r <= 10^9"),
    "minimum-cost-to-divide-array-into-subarrays": lambda nums, cost, k:
        length(nums, 1, 1000, "nums") + same_length(nums, cost, "nums/cost") + values(nums + cost, 1, 1000, "nums/cost")
        + in_range(k, 1, 1000, "k"),
    "maximize-active-section-with-trade-ii": lambda s, queries:
        length(s, 1, 10**5, "s") + length(queries, 1, 10**5, "queries") + only_chars(s, "01", "s")
        + rule(all(0 <= l <= r < len(s) for l, r in queries), "a query breaks 0 <= l <= r < n"),
    "count-beautiful-numbers": lambda l, r:
        rule(1 <= l <= r < 10**9, f"1 <= l <= r < 10^9 broken (l={l}, r={r})"),
    "maximize-subarrays-after-removing-one-conflicting-pair": lambda n, conflictingPairs:
        in_range(n, 2, 10**5, "n") + length(conflictingPairs, 1, 2 * n, "conflictingPairs")
        + values(flat(conflictingPairs), 1, n, "conflictingPairs") + rule(all(a != b for a, b in conflictingPairs), "a pair has equal ends"),
    "longest-common-prefix-of-k-strings-after-removal": lambda words, k:
        length(words, 1, 10**5, "words") + in_range(k, 1, len(words), "k")
        + rule(all(1 <= len(w) <= 10**4 for w in words), "a word is not 1-10^4 letters")
        + only_chars("".join(words), LOWER, "words") + in_range(sum(map(len, words)), 0, 10**5, "total length of words"),
    "longest-special-path-ii": valid_tree,
    "lexicographically-smallest-generated-string": lambda str1, str2:
        length(str1, 1, 10**4, "str1") + length(str2, 1, 500, "str2") + only_chars(str1, "TF", "str1") + only_chars(str2, LOWER, "str2"),
    "check-if-digits-are-equal-in-string-after-operations-ii": lambda s:
        length(s, 3, 10**5, "s") + only_chars(s, DIGITS, "s"),
    "maximize-the-distance-between-points-on-a-square": points_on_square,
    "permutations-iv": lambda n, k:
        in_range(n, 1, 100, "n") + in_range(k, 1, 10**15, "k"),
    "length-of-longest-v-shaped-diagonal-segment": lambda grid:
        grid_shape(grid, 1, 500, "grid") + values(flat(grid), 0, 2, "grid"),
    "count-substrings-divisible-by-last-digit": lambda s:
        length(s, 1, 10**5, "s") + only_chars(s, DIGITS, "s"),
    "maximize-the-minimum-game-score": lambda points, m:
        length(points, 2, 5 * 10**4, "points") + values(points, 1, 10**6, "points") + in_range(m, 1, 10**9, "m"),
    "separate-squares-ii": lambda squares: separate_squares(squares, 10**15),
    "shortest-matching-substring": lambda s, p:
        length(s, 1, 10**5, "s") + length(p, 2, 10**5, "p") + only_chars(s, LOWER, "s") + only_chars(p, LOWER | {"*"}, "p")
        + rule(p.count("*") == 2, f"p has {p.count('*')} '*' (exactly two allowed)"),
    "minimum-increments-for-target-multiples-in-an-array": lambda nums, target:
        length(nums, 1, 5 * 10**4, "nums") + length(target, 1, 4, "target") + rule(len(target) <= len(nums), "len(target) > len(nums)")
        + values(nums + target, 1, 10**4, "nums/target"),
    "maximum-difference-between-even-and-odd-frequency-ii": even_odd_frequency_ii,
    "frequencies-of-shortest-supersequences": shortest_supersequences,
    "minimum-cost-good-caption": lambda caption:
        length(caption, 1, 5 * 10**4, "caption") + only_chars(caption, LOWER, "caption"),
    "count-non-decreasing-subarrays-after-k-operations": lambda nums, k:
        length(nums, 1, 10**5, "nums") + values(nums, 1, 10**9, "nums") + in_range(k, 1, 10**9, "k"),
    "longest-special-path": valid_tree,
    "manhattan-distances-of-all-arrangements-of-pieces": lambda m, n, k:
        in_range(m, 1, 10**5, "m") + in_range(n, 1, 10**5, "n") + in_range(m * n, 2, 10**5, "m * n") + in_range(k, 2, m * n, "k"),
    "subsequences-with-a-unique-middle-mode-ii": lambda nums:
        length(nums, 5, 10**5, "nums") + values(nums, -10**9, 10**9, "nums"),
    "count-the-number-of-arrays-with-k-matching-adjacent-elements": lambda n, m, k:
        in_range(n, 1, 10**5, "n") + in_range(m, 1, 10**5, "m") + in_range(k, 0, n - 1, "k"),
    "find-the-lexicographically-largest-string-from-the-box-ii": lambda word, numFriends:
        length(word, 1, 2 * 10**5, "word") + only_chars(word, LOWER, "word") + in_range(numFriends, 1, len(word), "numFriends"),
    "maximize-subarray-sum-after-removing-all-occurrences-of-one-element": lambda nums:
        length(nums, 1, 10**5, "nums") + values(nums, -10**6, 10**6, "nums"),
    "smallest-substring-with-identical-characters-i": lambda s, numOps:
        length(s, 1, 1000, "s") + only_chars(s, "01", "s") + in_range(numOps, 0, len(s), "numOps"),
    "longest-palindrome-after-substring-concatenation-i": lambda s, t:
        length(s, 1, 30, "s") + length(t, 1, 30, "t") + only_chars(s + t, LOWER, "s/t"),
    "properties-graph": lambda properties, k:
        grid_shape(properties, 1, 100, "properties") + values(flat(properties), 1, 100, "properties")
        + in_range(k, 1, len(properties[0]), "k"),
    "find-the-minimum-amount-of-time-to-brew-potions": lambda skill, mana:
        length(skill, 1, 5000, "skill") + length(mana, 1, 5000, "mana") + values(skill + mana, 1, 5000, "skill/mana"),
    "maximize-score-after-pair-deletions": lambda nums:
        length(nums, 1, 10**5, "nums") + values(nums, -10**4, 10**4, "nums"),
    "maximize-active-section-with-trade-i": lambda s:
        length(s, 1, 10**5, "s") + only_chars(s, "01", "s"),
    "closest-equal-element-queries": lambda nums, queries:
        length(nums, 1, 10**5, "nums") + in_range(len(queries), 1, len(nums), "len(queries)")
        + values(nums, 1, 10**6, "nums") + values(queries, 0, len(nums) - 1, "queries"),
    "zero-array-transformation-iv": lambda nums, queries:
        length(nums, 1, 10, "nums") + values(nums, 0, 1000, "nums") + length(queries, 1, 1000, "queries")
        + rule(all(0 <= l <= r < len(nums) and 1 <= val <= 10 for l, r, val in queries), "a query breaks 0 <= l <= r < n or 1 <= val <= 10"),
    "choose-k-elements-with-maximum-sum": lambda nums1, nums2, k:
        length(nums1, 1, 10**5, "nums1") + same_length(nums1, nums2, "nums1/nums2") + values(nums1 + nums2, 1, 10**6, "nums1/nums2")
        + in_range(k, 1, len(nums1), "k"),
    "fruits-into-baskets-iii": lambda fruits, baskets:
        length(fruits, 1, 10**5, "fruits") + same_length(fruits, baskets, "fruits/baskets") + values(fruits + baskets, 1, 10**9, "fruits/baskets"),
    "apply-substitutions": apply_substitutions,
    "longest-palindromic-subsequence-after-at-most-k-operations": lambda s, k:
        length(s, 1, 200, "s") + in_range(k, 1, 200, "k") + only_chars(s, LOWER, "s"),
    "sum-of-k-subarrays-with-length-at-least-m": lambda nums, k, m:
        length(nums, 1, 2000, "nums") + values(nums, -10**4, 10**4, "nums") + in_range(m, 1, 3, "m")
        + in_range(k, 1, len(nums) // m, "k (at most floor(len(nums) / m))"),
    "maximize-profit-from-task-assignment": lambda workers, tasks:
        length(workers, 1, 10**5, "workers") + values(workers, 1, 10**9, "workers") + length(tasks, 1, 10**5, "tasks")
        + rule(all(len(t) == 2 for t in tasks), "a task is not of length 2") + values(flat(tasks), 1, 10**9, "tasks"),
    "maximum-sum-with-at-most-k-elements": lambda grid, limits, k:
        grid_shape(grid, 1, 500, "grid") + same_length(grid, limits, "grid/limits") + values(flat(grid), 0, 10**5, "grid")
        + values(limits, 0, len(grid[0]), "limits") + in_range(k, 0, min(len(grid) * len(grid[0]), sum(limits)), "k"),
    "maximum-coin-collection": lambda lane1, lane2:
        length(lane1, 1, 10**5, "lane1") + same_length(lane1, lane2, "lane1/lane2") + values(lane1 + lane2, -10**9, 10**9, "lanes"),
    "find-the-number-of-copy-arrays": lambda original, bounds:
        length(original, 2, 10**5, "original") + same_length(original, bounds, "original/bounds") + values(original, 1, 10**9, "original")
        + rule(all(1 <= low <= high <= 10**9 for low, high in bounds), "a bound breaks 1 <= low <= high <= 10^9"),
    "find-minimum-cost-to-remove-array-elements": lambda nums:
        length(nums, 1, 1000, "nums") + values(nums, 1, 10**6, "nums"),
    "eat-pizzas": lambda pizzas:
        length(pizzas, 4, 2 * 10**5, "pizzas") + values(pizzas, 1, 10**5, "pizzas")
        + rule(len(pizzas) % 4 == 0, f"n={len(pizzas)} is not a multiple of 4"),
    "select-k-disjoint-special-substrings": lambda s, k:
        length(s, 2, 5 * 10**4, "s") + in_range(k, 0, 26, "k") + only_chars(s, LOWER, "s"),
    "longest-common-prefix-after-at-most-one-removal": lambda s, t:
        length(s, 1, 10**5, "s") + length(t, 1, 10**5, "t") + only_chars(s + t, LOWER, "s/t"),
    "sort-matrix-by-diagonals": lambda grid:
        length(grid, 1, 10, "grid") + rule(all(len(row) == len(grid) for row in grid), "grid is not square")
        + values(flat(grid), -10**5, 10**5, "grid"),
    "assign-elements-to-groups-with-constraints": lambda groups, elements:
        length(groups, 1, 10**5, "groups") + length(elements, 1, 10**5, "elements") + values(groups + elements, 1, 10**5, "groups/elements"),
    "separate-squares-i": lambda squares: separate_squares(squares, 10**12),
    "maximum-manhattan-distance-after-k-changes": lambda s, k:
        length(s, 1, 10**5, "s") + in_range(k, 0, len(s), "k") + only_chars(s, "NSEW", "s"),
    "count-mentions-per-user": count_mentions,
    "maximum-frequency-after-subarray-operation": lambda nums, k:
        length(nums, 1, 10**5, "nums") + values(nums, 1, 50, "nums") + in_range(k, 1, 50, "k"),
    "permutations-iii": lambda n:
        in_range(n, 1, 10, "n"),
    "reschedule-meetings-for-maximum-free-time-i": lambda eventTime, k, startTime, endTime:
        meetings(eventTime, startTime, endTime) + in_range(k, 1, len(startTime), "k"),
    "reschedule-meetings-for-maximum-free-time-ii": meetings,
    "maximum-and-minimum-sums-of-at-most-size-k-subsequences": lambda nums, k:
        length(nums, 1, 10**5, "nums") + values(nums, 0, 10**9, "nums") + in_range(k, 1, min(70, len(nums)), "k"),
}


def broken_constraints(task_id: str, inputs: dict) -> list:
    """What the inputs of one test break, as a list of short descriptions (empty = valid input)."""
    try:
        return CHECKS[task_id](**inputs)
    except (TypeError, ValueError, IndexError) as error:  # malformed input, e.g. a pair with 3 numbers
        return [f"malformed input ({type(error).__name__}: {error})"]
