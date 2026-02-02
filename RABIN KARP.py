def rabin_karp(text, pattern):
    d = 256
    q = 101

    n = len(text)
    m = len(pattern)

    p = 0   # hash value for pattern
    t = 0   # hash value for text
    h = 1

    # The value of h = pow(d, m-1) % q
    for i in range(m - 1):
        h = (h * d) % q

    # Calculate initial hash values
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    # Slide the pattern over text
    for i in range(n - m + 1):
        if p == t:
            # Check characters one by one
            if text[i:i+m] == pattern:
                print("Pattern found at index", i)

        # Calculate hash for next window
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t = t + q


# Example usage
text = "ABCCDDAEFG"
pattern = "CDD"

rabin_karp(text, pattern)