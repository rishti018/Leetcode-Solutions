class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Dictionary mein hum number aur uski index store karenge
        seen = {}
        
        # enumerate() se ek saath index aur value milti hai
        for i, num in enumerate(nums):
            # Complement = target - current number
            complement = target - num
            
            # Agar complement pehle se dictionary mein hai, toh answer mil gaya
            if complement in seen:
                return [seen[complement], i]
            
            # Nahi toh current number ko dictionary mein daal do
            seen[num] = i
        
        # Problem guarantee karti hai ki answer hamesha milega, toh ye line kabhi execute nahi hogi
        return []