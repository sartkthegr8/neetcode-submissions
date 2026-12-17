class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        if not strs:
            return ""

        i = 0
        count = []

        while i < len(strs[0]):

            ch = strs[0][i]
            j = 1

            while j < len(strs):

                if i >= len(strs[j]):
                    return "".join(count)

                if ch != strs[j][i]:
                    return "".join(count)

                j += 1

            count.append(ch)
            i += 1

        return "".join(count)