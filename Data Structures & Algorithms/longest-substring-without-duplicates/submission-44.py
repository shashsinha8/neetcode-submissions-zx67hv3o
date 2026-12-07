class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        Input: s = "zxyzxyz"
        Output: 3
        zxyzxyz
         l r
        l 0
        r 3z
        s[l:r] = zxyz

        l = 0 
        r = 1
        answer = 0
        while r < len(s):
            while s[r] not in s[l:r] and r < len(s):
                answer = max(answer, r-l+1)
                r+=1
            if s[l] == s[r]:
                l+=1
                r+=1
            


        curr = "zx"

        '''
        if len(s) == 0: 
            return 0
        elif len(s) == 1:
            return 1 

        l = 0 
        r = 0
        answer = 0
        while r < len(s):
            if s[r] not in s[l:r]:
                r+=1
            else:
                l +=1
            answer = max(answer, r-l)
        return answer