class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Use bucket sort somehow
        # First get the frequencies
        freq = {}
        for i in range(len(nums)):
            if nums[i] not in freq:
                freq[nums[i]] =0
            freq[nums[i]] +=1
        # {number: count}
        # I need to place these into an array of indices, where indices are the count
        array = [[] for _ in range(len(nums)+1)]
        # Can I directly place the freq hashmap into the array, no I don't think so
        # flip the hashmaps' key/value
        result = []
        for num, count in freq.items():
            array[count].append(num)
        # To get the top k frequent elements, iterate the array backwards
        for i in range(len(array)-1,-1,-1):
            for j in array[i]:
                if len(result) == k:
                    break
                result.append(j)
        return result


