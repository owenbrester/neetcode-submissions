class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            if n not in count:
                count[n] = 0
            count[n] += 1

        sorted_pairs = sorted(count.items(), key=lambda pair: pair[1], reverse=True)
        top_k = sorted_pairs[:k]
        return [pair[0] for pair in top_k]