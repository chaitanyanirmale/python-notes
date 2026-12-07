def two_sum(arr, target):
  for i in range(len(arr)):
    for j in range(i+1, len(arr)):
      if arr[i] + arr[j] == target:
        return i, j

arr = [2, 7, 11, 15] 
# print(two_sum(arr, 9))
#---------------------------------------------------
class Solution:
  def longestCommonPrefix(self, strs: list[str]) -> str:
      for i in range(len(strs[0])):
        char = strs[0][i]
        for word in strs[1:]:
          if i >= len(word) or word[i] != char:
            return strs[0][:i]
      return strs[0]

solution = Solution()
result = solution.longestCommonPrefix(['flower', 'flow', 'flight'])
# print(result)
#-------------------------------------------------
