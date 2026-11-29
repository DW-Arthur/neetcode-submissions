class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Use a hashmap to store all the unique numbers and the frequencyies
        freq = {}
        for i in nums:
            if i not in freq:
                freq[i] = 0
            freq[i] +=1
        sorted_items = sorted(freq.items(), key=lambda item:item[1], reverse=True)
        result = []
        for key, value in sorted_items:
            if len(result) == k:
                break
            result.append(key)
        return result