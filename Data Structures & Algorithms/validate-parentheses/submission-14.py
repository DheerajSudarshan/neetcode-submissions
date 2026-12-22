class Solution:
    def isValid(self, s: str) -> bool:
        valid = {       
                    '}':'{',
                    ']':'[',
                    ')':'('
                 }
        arr = []
        if len(s) == 1 or len(s) == 0:
            return False 
        for i in s:
            if i in valid.values():
                arr.append(i)
            elif len(arr) > 0 and valid[i] == arr.pop():
                continue
            else:
                return False
        return len(arr) == 0

            

