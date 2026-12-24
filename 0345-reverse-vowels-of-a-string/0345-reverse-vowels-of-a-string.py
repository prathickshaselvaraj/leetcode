class Solution(object):
    def reverseVowels(self, s):
        """
        :type s: str
        :rtype: str
        """
        left=0
        right=len(s)-1
        store=list(s)
        vowels="aeiouAEIOU"
        while left<right:
            while left<right and store[right] not in vowels:
                right-=1
            while left<right and store[left] not in vowels:
                left+=1
            store[left],store[right]=store[right],store[left]
            left+=1
            right-=1
        return "".join(store)
