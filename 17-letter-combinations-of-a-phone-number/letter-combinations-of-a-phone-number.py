class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        keypad = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"
        }
        
        res=[]

        def backtrack(i:int , path:list[str]):
            # base case 

            if len(digits) == i:
                res.append(''.join(path))
                return

            for letter in keypad[digits[i]]:
                path.append(letter)
                backtrack(i+1,path)
                path.pop()
        backtrack(0,[])
        return res
