class Solution:
    def maximumSwap(self, num: int) -> int:
        digits = list(str(num))  # Make the digits mutable.
        last = [-1] * 10  # Store the last position of each digit.

        for i, ch in enumerate(digits):  # Record each digit's last position.
            last[int(ch)] = i  # Update the position for this digit.

        for i, ch in enumerate(digits):  # Find the leftmost digit to improve.
            digit = int(ch)  # Read the current digit.
            for larger in range(9, digit, -1):  # Try larger digits from greatest to least.
                if last[larger] > i:  # Ensure the larger digit is to the right.
                    digits[i], digits[last[larger]] = digits[last[larger]], digits[i]  # Make the best swap.
                    return int("".join(digits))  # Return the swapped number.

        return num  # No improving swap exists.

