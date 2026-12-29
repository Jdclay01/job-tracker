# 1.) Reverse a string
def reverse_string(s):
    return s[::-1]

print(reverse_string("Hello, World!"))  # Output: !dlroW ,olleH


# 2.) Find duplicate in an array
def find_duplicate(nums):
    seen = set()
    dups = set()
    for num in nums:
        if num in seen:
            dups.add(num)
        seen.add(num)
    return list(dups)

print(find_duplicate([1, 2, 3, 2, 4, 5, 3]))  # Output: [2, 3]
