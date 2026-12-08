class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        Hash = {}
        Buckets = [[] for _ in range(len(nums) + 1)]

        for n in nums:
            Hash[n] = 1 + Hash.get(n, 0)

        for n, f in Hash.items():
            Buckets[f].append(n)

        res = []
        for i in range(len(Buckets) - 1, 0, -1):
            for n in Buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res


        