class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        grid = list(hamsters)
        buckets = 0

        for i in range(n):
            if grid[i] != "H":
                continue

            if i > 0 and grid[i - 1] == "B":
                continue
            if i + 1 < n and grid[i + 1] == ".":
                grid[i + 1] = "B"
                buckets += 1
            elif i > 0 and grid[i - 1] == ".":
                grid[i - 1] = "B"
                buckets += 1
            else:
                return -1

        return buckets