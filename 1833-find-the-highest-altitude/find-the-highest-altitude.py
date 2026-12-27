class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        best =0
        curr=0

        for x in gain:
            curr += x
            best=max(best,curr)
        return best
        