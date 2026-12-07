class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for number in nums:
            if number in freq:
                freq[number] = freq.get(number, 0) + 1
            else:
                freq[number] = 1
        top_wyniki = sorted(freq, key=freq.get, reverse=True)
        result = top_wyniki[0:k]
        return result