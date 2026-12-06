class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for s in strs: 
            output += f"{len(s)}#{s}"
        print(output)
        return output

    def decode(self, s: str) -> List[str]:
        answer = []
        i = 0
        while i < (len(s)):
            length = ""
            while s[i] != "#":
                length += s[i]
                i += 1
            print(length)
            test = int(length)
            answer.append(f"{s[i+1:i+1+test]}")
            i = i+1+int(length)

            
        return answer
