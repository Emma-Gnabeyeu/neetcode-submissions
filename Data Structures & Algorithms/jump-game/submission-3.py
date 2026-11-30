class Solution:
    def canJump_(self, nums: List[int]) -> bool:
        n = len(nums) # Top-dow Memoization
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

    def canJump(self, nums: List[int]) -> bool:
        n = len(nums) # Bottom-up dp
        dp = [False]*n # Index i is True if I can go from i to the end
        dp[-1] = True
        for i in range(n-2,-1,-1):
            n_max = min(n,i+nums[i]+1)
            for j in range(i+1, n_max):
                if dp[j] == True: # we check any reachable index from i
                    dp[i] = True
                    break # once any reachable index has been found
            
        return dp[0]

            
        