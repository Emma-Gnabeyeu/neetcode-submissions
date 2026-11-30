class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        Memo = {} # whether the last index is reachable from i
        def dfs(i):
            if i in Memo: # if i already in memo, return it
                return Memo[i]
            if i==n-1: # if reach last index, return True
                return True

            n_max = min(n, i + nums[i]+1) # I can jump in any form i+1 to i + nums[i]
            for j in range(i+1, n_max):
                if dfs(j):
                    Memo[i] = True
                    return True
 
            Memo[i] = False
            return False
        return dfs(0)

            
        