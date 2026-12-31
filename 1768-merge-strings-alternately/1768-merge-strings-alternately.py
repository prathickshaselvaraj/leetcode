class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        i,j=0,0
        merge=[]
        l1,l2=len(word1),len(word2)
        while i<l1 and j<l2:
            merge.append(word1[i])
            merge.append(word2[j])
            i+=1
            j+=1
        if i<l1:
            merge.append(word1[i:])
        elif j<l2:
            merge.append(word2[j:])
        return "".join(merge)
        