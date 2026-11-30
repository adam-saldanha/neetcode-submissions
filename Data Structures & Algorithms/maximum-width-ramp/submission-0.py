class Solution:
    def maxWidthRamp(self, nums: List[int]) -> int:
        candidates = []  # Store indices that may start the widest ramp.
        for i, value in enumerate(nums):  # Visit each possible left endpoint.
            if not candidates or value < nums[candidates[-1]]:  # Keep only new lower values.
                candidates.append(i)  # Save this index as a candidate.

        widest = 0  # Track the largest valid width found.
        for j in range(len(nums) - 1, -1, -1):  # Try right endpoints from farthest to nearest.
            while candidates and nums[candidates[-1]] <= nums[j]:  # Match every valid candidate.
                widest = max(widest, j - candidates.pop())  # Update the width and discard the match.
        return widest
