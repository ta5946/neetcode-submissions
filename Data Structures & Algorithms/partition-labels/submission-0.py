class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        subs, chars = [s[0]], [s[0]]
        lengths = []
        for i in range(1, len(s)):
            if s[i] in chars or any(c in s[i:] for c in chars):
                subs.append(s[i])
                if s[i] not in chars:
                    chars.append(s[i])
            else:
                lengths.append(len(subs))
                subs, chars = [s[i]], [s[i]]
        lengths.append(len(subs))
        return lengths
