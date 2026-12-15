class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        # Step 1: Count frequency
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 2: Sort based on frequency
        sorted_nums = sorted(freq, key=lambda x: freq[x], reverse=True)

        # Step 3: Return first k elements
        return sorted_nums[:k]

