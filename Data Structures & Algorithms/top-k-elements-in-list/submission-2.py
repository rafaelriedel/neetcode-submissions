class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # I can't solve by myself, I had to watch for the solution
        
        count_hmap = {}
        freq = [[] for _ in range(len(nums) + 1)]
        # first count
        for i in nums:
            count_hmap[i] = 1 + count_hmap.get(i, 0)

        # then bucket it        
        for n, c in count_hmap.items():
            freq[c].append(n)


        output = []
        for i in range(len(freq) - 1, 0, -1):
            for j in freq[i]:
                output.append(j)
                if len(output) == k:
                    return output
