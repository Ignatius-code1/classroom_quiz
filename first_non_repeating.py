def first_non_repeating_char(s):
    from collections import Counter
    counts = Counter(s)
    return next((c for c in s if counts[c] == 1), None)

print(first_non_repeating_char("Hello")) 
print(first_non_repeating_char("Swiss")) 