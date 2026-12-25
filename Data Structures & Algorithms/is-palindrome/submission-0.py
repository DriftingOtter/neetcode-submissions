class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = s.lower()
        low = 0
        high = len(a) - 1

        while low < high:
            if not a[low].isalnum():
                low += 1
            elif not a[high].isalnum():
                high -= 1
            else:
                if a[low] != a[high]:
                    return False
                low += 1
                high -= 1

        return True