class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        """
        Calculate minimum operations to move all balls to each position.
      
        Args:
            boxes: String where '1' represents a ball and '0' represents empty box
          
        Returns:
            List where result[i] is the minimum operations to move all balls to position i
        """
        n = len(boxes)
      
        # left_cost[i]: total cost to move all balls from left side (0 to i-1) to position i
        left_cost = [0] * n
      
        # right_cost[i]: total cost to move all balls from right side (i+1 to n-1) to position i
        right_cost = [0] * n
      
        # Calculate left side costs
        # balls_count tracks number of balls seen so far from the left
        balls_count = 0
        for i in range(1, n):
            # If previous position has a ball, increment the count
            if boxes[i - 1] == '1':
                balls_count += 1
            # Cost at position i = cost at position i-1 + number of balls that need to move one more step
            left_cost[i] = left_cost[i - 1] + balls_count
      
        # Calculate right side costs
        # Reset balls_count for right side calculation
        balls_count = 0
        for i in range(n - 2, -1, -1):
            # If next position has a ball, increment the count
            if boxes[i + 1] == '1':
                balls_count += 1
            # Cost at position i = cost at position i+1 + number of balls that need to move one more step
            right_cost[i] = right_cost[i + 1] + balls_count
      
        # Total cost for each position is sum of left and right costs
        return [left + right for left, right in zip(left_cost, right_cost)]
