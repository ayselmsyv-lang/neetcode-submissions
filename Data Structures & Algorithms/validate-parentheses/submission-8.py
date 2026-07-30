class Solution:
    def isValid(self, s: str) -> bool:
        count=0
        for i in range (0,len(s)-1):
            if s[i]=='(' and s[1+i]==')':
                count+=1
            if s[i]=='[' and s[1+i]==']':
                count+=1
            if s[i]=='{' and s[1+i]=='}':
                count+=1
        if count!=len(s)/2:
            i,count=0,0
            while i<=len(s)-1-i:
                if s[i]=='(' and s[-1-i]==')':
                    count+=1
                if s[i]=='[' and s[-1-i]==']':
                    count+=1
                if s[i]=='{' and s[-1-i]=='}':
                    count+=1
                i+=1
        if count==len(s)/2:
            return True
        return False
