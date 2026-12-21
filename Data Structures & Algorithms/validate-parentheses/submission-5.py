class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        hashMap = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if stack and c in hashMap:
                if stack[-1] == hashMap[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        if stack:
            return False
        return True