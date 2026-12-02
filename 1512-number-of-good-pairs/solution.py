from typing import List
from collections import Counter

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        # Initialize the count of good pairs
        good_pairs_count = 0
      
        # Counter to track frequency of each number seen so far
        frequency_map = Counter()
      
        # Iterate through each number in the array
        for num in nums:
            # For current number, add count of how many times we've seen it before
            # This represents all valid pairs (i, j) where i < j and nums[i] == nums[j]
            good_pairs_count += frequency_map[num]
          
            # Increment the frequency of current number for future iterations
            frequency_map[num] += 1
      
        return good_pairs_count
