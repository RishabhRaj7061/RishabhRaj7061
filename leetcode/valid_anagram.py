# LeetCode 242: Valid Anagram
# Frequency count approach: O(n) time, O(1) space for lowercase letters.

from collections import Counter


def is_anagram(s, t):
    return Counter(s) == Counter(t)


if __name__ == '__main__':
    assert is_anagram('anagram', 'nagaram')
    assert not is_anagram('rat', 'car')
    print('ok')
