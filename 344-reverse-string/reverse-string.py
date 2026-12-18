class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """
        st = 0
        en = len(s)-1
        for i in range(len(s)//2):
            if st < en:
                s[st], s[en] = s[en], s[st]
                st += 1
                en -= 1
        print(s)