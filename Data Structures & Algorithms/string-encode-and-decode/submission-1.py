class Solution:

    def encode(self, strs: List[str]) -> str:
            lng = ""

            for word in strs:
                l = len(word)
                encoded = str(l) + "#" + word
                lng += encoded

            return lng

    def decode(self, s: str) -> List[str]:
           res = []
           i = 0

           while i < len(s):
                j = s.find("#", i)

                ln = int(s[i:j])

                word = s[j+1:j+1+ln]
                res.append(word)

                i = j + 1 + ln

           return res     