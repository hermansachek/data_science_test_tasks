def     even_no_duplicates_value(nums):
    even_only = (n for n in nums if isinstance(n, int) and n % 2 == 0)
    no_dups = set(even_only)
    return sorted(no_dups, reverse = True)