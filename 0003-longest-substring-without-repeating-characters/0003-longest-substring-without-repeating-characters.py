class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        max_len =0
        c = []
        for i in s:
            if i in c:
                while i in c:
                    c.pop(0)
            c.append(i)
            max_len = max(max_len,len(c))

        return max_len


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna