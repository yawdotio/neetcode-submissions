class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Find the counts of the items in the array
        # Extract the to k counts

        counts =  {}
        freq = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        for i in counts:
            freq[counts[i]].append(i)
        
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res