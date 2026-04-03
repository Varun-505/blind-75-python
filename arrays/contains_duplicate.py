def contains_duplicate(nums):
    """
    Returns True if any value appears at least twice in the list,
    otherwise returns False.
    """
    seen = set()
    
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    
    return False

if __name__ == "__main__":
    nums = list(map(int, input("Enter numbers: ").split()))
    result = contains_duplicate(nums)
    print("Contains duplicate:", result)