class Solution:
    def countNumbersWithUniqueDigits(self, n: int) -> int:
        if n == 0:
            return 1
        
        total_count = 10
        unique_digits = 9
        available_digits = 9
        
        for i in range(2, n + 1):
            unique_digits *= available_digits
            total_count += unique_digits
            available_digits -= 1
            
        return total_count