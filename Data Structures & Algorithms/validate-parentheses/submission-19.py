class Solution:
    def isValid(self, s: str) -> bool:
        
        if len(s) % 2 != 0:
            return False
        
        stack = []
        mp = {
            ")":"(",
            "]":"[",
            "}":"{",
        }

        for c in s:
            if c not in mp: 
                stack.append(c)
            elif c in mp: 
                if stack and stack[-1] == mp[c]:
                    stack.pop()
                else: 
                    return False
        if stack: 
            return False
        else:
            return True
            


            