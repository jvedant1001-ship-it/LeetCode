class Solution:
    def numSub(self, s: str) -> int:
        """
        Count the number of substrings that contain only '1's.
      
        For each position, if it's '1', we extend the current sequence
        and add the length to the answer (all substrings ending at this position).
        If it's '0', we reset the counter.
      
        Args:
            s: Binary string containing only '0's and '1's
          
        Returns:
            Number of substrings with only '1's, modulo 10^9 + 7
        """
        MOD = 10**9 + 7
        total_count = 0  # Total number of valid substrings
        consecutive_ones = 0  # Length of current consecutive '1's sequence
      
        # Iterate through each character in the string
        for char in s:
            if char == "1":
                # Extend the current sequence of '1's
                consecutive_ones += 1
                # Add all substrings ending at current position
                # (consecutive_ones represents how many valid substrings end here)
                total_count += consecutive_ones
            else:
                # Reset counter when we encounter '0'
                consecutive_ones = 0
      
        # Return result modulo 10^9 + 7 to prevent overflow
        return total_count % MOD
