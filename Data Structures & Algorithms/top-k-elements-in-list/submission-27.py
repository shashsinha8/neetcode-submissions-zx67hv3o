class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count_map = {}

        for n in nums:
            count_map[n] = 1 + count_map.get(n, 0)
        
        freq_map = [[] for n in range(len(nums)+1)]

        for key, value in count_map.items():
            freq_map[value].append(key)
        
        # print(freq_map)
        ans = []
        for i in range(len(freq_map)-1, -1, -1):
            # print("i=",i)
            for j in freq_map[i]:
                # print("j=",j)
                if len(ans) != k:
                    ans.append(j)
                else:
                    break
        return ans