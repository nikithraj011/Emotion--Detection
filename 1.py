# n=int(input())
# arr=list(map(int,input().split()))
# c=0
# max_val=-float('inf')
# for i in reversed(arr):
#     if i > max_val:
#         c+=1
#         max_val=i
# print(c)

# s= input()
# res=""
# count=0
# for c in s:
#   if c =='0' and count> 0:
#     res += chr(ord('A')+ count-1)
#     count = 0
#   else:
#     count +=1
# if s[len(s)-1]=='1':
#   res += chr(ord('A')+ count-1)
# print(res)

# s=input()
# c1=input()
# c2=input()
# new=""
# for i in range(len(s)):
#   if s[i]==c1:
#     new+=c2
#   elif s[i] == c2:
#       new += c1  # Replace c2 with c1
#   else:
#       new += s[i]
# print(new)

class slon:
    def replace_(self,s,ch1,ch2):
        if s is None:
            return None
        for i in s:
            if ch1==i:
                res=s.replace(ch1,ch2)
            else:
                res=s.replace(ch2,ch1)
            return res
s=input()       
ch1=input()
ch2=input()
ob=slon()
print(ob.replace_(s,ch1,ch2))
    

