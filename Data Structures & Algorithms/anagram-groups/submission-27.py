from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        mp = defaultdict(list)
        def counter(s):
            count = [0] * 26
            for c in s:
                count[ord(c)-ord("a")] += 1
            return tuple(count)


        for s in strs: 
            mp[counter(s)].append(s)
        
        return list(mp.values())