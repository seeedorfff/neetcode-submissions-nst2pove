class Solution:

    #delimiter -> @

    def encode(self, strs: List[str]) -> str:
        res = ""

        for s in strs:
            res += str(len(s)) + "@" + s
        return res

    #   "3@aba4@ijkl"
    #    i    i
    #     j
    def decode(self, s: str) -> List[str]:
        res, i = [], 0  # i -> position in input str

        while i < len(s):
            j = i
            while s[j] != "@":
                j += 1
            str_length = int(s[i:j])

            res.append(s[j + 1 : j + 1 + str_length])

            i = j + 1 + str_length
        return res



