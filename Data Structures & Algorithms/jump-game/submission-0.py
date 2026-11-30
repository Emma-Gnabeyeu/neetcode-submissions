class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        Memo = {} # whether the last index is reachable from i
        def dfs(i):
            if i in Memo:
                return Memo[i]
            if i==n-1:
                return True
            # if Memo[i] == 0:
            #    return False

            n_max = min(n, i + nums[i]+1)
            for j in range(i+1, n_max):
                if dfs(j):
                    Memo[i] = True
                    return True
 
            Memo[i] = False
            return False
        return dfs(0)

            
        