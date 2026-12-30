import bisect, random
class Solution:
    def __init__(self, w):
        self.pref = []
        s = 0
        for x in w:
            s += x
            self.pref.append(s)
    def pickIndex(self):
        target = random.randint(1, self.pref[-1])
        return bisect.bisect_left(self.pref, target)