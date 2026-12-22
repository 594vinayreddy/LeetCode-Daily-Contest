class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        word_dict = Counter(s)
        frequencies = sorted(word_dict.values())

        operations = 0

        for i in range(len(frequencies) - k):
            operations += frequencies[i]

        return operations