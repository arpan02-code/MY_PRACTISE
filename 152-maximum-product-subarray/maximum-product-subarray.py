class Solution:

  def maxProduct(self, nums: list[int]) -> int:
    cur_max = nums[0]
    cur_min = nums[0]
    ans = nums[0]

    for x in nums[1:]:
      temp_max = max(x, cur_max * x, cur_min * x)
      cur_min = min(x, cur_max * x, cur_min * x)
      cur_max = temp_max
      ans = max(ans, cur_max)

    return ans