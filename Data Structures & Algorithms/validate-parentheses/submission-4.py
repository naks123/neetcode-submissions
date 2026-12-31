class Solution:
    def isValid(self, s: str) -> bool:
        stk = []
        n = len(s)
        for i in range(n):
            if s[i] == "(" or s[i] == "[" or s[i] == "{":
                stk.append(s[i])
            elif s[i] == ")":
                if stk and stk[-1] == "(":
                    stk.pop()
                else:
                    return False
            elif s[i] == "]":
                if stk and stk[-1] == "[":
                    stk.pop()
                else:
                    return False
            else:
                if stk and stk[-1] == "{":
                    stk.pop()
                else:
                    return False
      
        return not stk
      
      
