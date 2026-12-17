
class Solution:
    def topKFrequent(self, nums, k):
        d = {}

        for i in nums:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        res = sorted(d, key=d.get, reverse=True)

        return res[:k]

        