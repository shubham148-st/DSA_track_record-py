class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        allowed: dict[str, set[str]] = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                c = sub[j]
                t = s[i + j]
                if c != t and t not in allowed[c]:
                    ok = False
                    break
            if ok:
                return True

        return False