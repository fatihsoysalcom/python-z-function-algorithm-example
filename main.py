#!/usr/bin/env python3

def calculate_z_array(s):
    """
    Calculates the Z-array for a given string s.
    Z[i] is the length of the longest common prefix between s and the suffix of s starting at i.
    """
    n = len(s)
    z = [0] * n

    # Z[0] is typically defined as the length of the string itself,
    # as it's the longest common prefix of S with S[0:] (which is S).
    # This aligns with the article's definition for Z[i].
    z[0] = n

    l, r = 0, 0  # l and r define the current 'Z-box' [l, r]
    for i in range(1, n):
        # If i is within the current Z-box [l, r], we can potentially
        # use previous calculations to initialize z[i].
        if i <= r:
            # The value z[i-l] gives the LCP for the substring starting at i-l
            # within the Z-box. We take the minimum of this value and the
            # remaining length of the current Z-box (r - i + 1).
            z[i] = min(r - i + 1, z[i - l])

        # Naively extend the match from z[i] or 0 until a mismatch is found
        # or the end of the string is reached. This is the core comparison step.
        while i + z[i] < n and s[z[i]] == s[i + z[i]]:
            z[i] += 1

        # If the current match extends beyond the current Z-box,
        # update the Z-box boundaries.
        if i + z[i] - 1 > r:
            l = i
            r = i + z[i] - 1

    return z

def find_pattern_occurrences(text, pattern):
    """
    Finds all occurrences of a pattern in a text using the Z-algorithm.
    This is a common application of the Z-function for text matching.
    """
    # Construct a combined string: Pattern + Separator + Text
    # The separator character ('$') must not appear in the pattern or text.
    combined_string = pattern + "$" + text
    z_array = calculate_z_array(combined_string)

    pattern_len = len(pattern)
    text_len = len(text)

    occurrences = []
    # We start checking from index len(pattern) + 1 because that's where the text starts
    # in the combined string, after the pattern and the separator.
    for i in range(len(pattern) + 1, len(combined_string)):
        # If Z[i] equals the pattern length, it means the substring starting at i
        # in the combined string is exactly the pattern.
        # The actual index in the original text is i - (pattern_len + 1).
        if z_array[i] == pattern_len:
            occurrences.append(i - (pattern_len + 1))

    return occurrences


if __name__ == "__main__":
    print("--- Z-Array Calculation Examples ---")

    # Example from the article: S = "ababa"
    text1 = "ababa"
    z_array1 = calculate_z_array(text1)
    print(f"Text: '{text1}'")
    print(f"Z-Array: {z_array1}") # Expected: [5, 0, 3, 0, 1]

    # Another common example
    text2 = "aaaaa"
    z_array2 = calculate_z_array(text2)
    print(f"\nText: '{text2}'")
    print(f"Z-Array: {z_array2}") # Expected: [5, 4, 3, 2, 1]

    text3 = "abacaba"
    z_array3 = calculate_z_array(text3)
    print(f"\nText: '{text3}'")
    print(f"Z-Array: {z_array3}") # Expected: [7, 0, 1, 0, 3, 0, 1]

    print("\n--- Pattern Matching Examples (using Z-function) ---")

    main_text1 = "ababaaababa"
    search_pattern1 = "aba"
    occurrences1 = find_pattern_occurrences(main_text1, search_pattern1)
    print(f"Main Text: '{main_text1}'")
    print(f"Search Pattern: '{search_pattern1}'")
    print(f"Occurrences found at indices: {occurrences1}") # Expected: [0, 2, 5, 8]

    main_text2 = "banana"
    search_pattern2 = "ana"
    occurrences2 = find_pattern_occurrences(main_text2, search_pattern2)
    print(f"\nMain Text: '{main_text2}'")
    print(f"Search Pattern: '{search_pattern2}'")
    print(f"Occurrences found at indices: {occurrences2}") # Expected: [1, 3]

    main_text3 = "loremipsumdolorsitlor"
    search_pattern3 = "lor"
    occurrences3 = find_pattern_occurrences(main_text3, search_pattern3)
    print(f"\nMain Text: '{main_text3}'")
    print(f"Search Pattern: '{search_pattern3}'")
    print(f"Occurrences found at indices: {occurrences3}") # Expected: [0, 18]
