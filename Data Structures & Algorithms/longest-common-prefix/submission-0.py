class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        reference = strs[0]
        prefix_length = len(reference)

        for word in strs[1:]:
            limit = min(prefix_length, len(word))
            index = 0
            while index < limit and reference[index] == word[index]:
                index += 1
            prefix_length = index
            if prefix_length == 0:
                return ""

        return reference[:prefix_length]
        