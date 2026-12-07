class Solution:
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        buckets = 0
        s = list(hamsters)

        for i in range(n):
            if s[i] == 'H':
                if i > 0 and s[i - 1] == 'B':
                    continue

                elif i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    buckets += 1

                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    buckets += 1

                else:
                    return -1

        return buckets