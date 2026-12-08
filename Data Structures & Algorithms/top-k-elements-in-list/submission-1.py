class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        Frequency = {}
        
        for i in nums:
            Frequency[i] = Frequency.get(i,0) + 1
        
        result = sorted(Frequency, key=Frequency.get, reverse = True)
        return result[:k]