from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        # Format each word as: <length>#<word>
        # Putting the delimiter after the length separates the number from the text
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # 1. Advance j until we find the '#' delimiter after the length
            j = i
            while s[j] != "#":
                j += 1

            # 2. Extract the full integer length (supports multi-digit lengths like 10, 125, etc.)
            length = int(s[i:j])

            # 3. Slice out the exact word using the length
            start = j + 1
            end = start + length
            res.append(s[start:end])

            # 4. Jump straight to the start of the next encoded word
            i = end

        return res