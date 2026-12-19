class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        c = ""
        for w in words:
            c += w
            if c==s:
                return True
            if len(c)>len(s):
                return False
        return False