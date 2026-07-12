"""
    Problem name: All Subsequences of a String
    Platform: Leetcode
"""

class Solution:
	def powerSet(self, s):
		ans=[]
		def solve(idx,cur):
			if idx==len(s):
				ans.append(cur)
				return
			solve(idx+1,cur+s[idx])
			solve(idx+1,cur)
		solve(0,"")
		ans.sort()
		return ans