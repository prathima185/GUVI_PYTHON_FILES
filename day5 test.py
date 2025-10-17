"""lst=[1,2,3,4,5]
target=4
for i in lst:
    if i==4:
        print("target value is present")
    else:
        print("target is not found")"""
"""str=("banana")
count=0
for i in str:
    if i=="a":
        count+=1
        print(count)"""
"""def palindrome():
    str="malayalam"
    if str==str[::-1]:
        print("it is a palindrome")
    else:
        print("it is not a palindrome")
palindrome()"""
"""n=int(input("enter the number:"))
factorial=1
for i in range(1,n+1):
      factorial*=i
print(factorial)"""
lst=[1,4,6,7,8]
even=list(filter(lambda x:x%2==0,lst))
sq=list(map(lambda x:x**2,even))
print(sum(sq))
    
    
        
     
    
    
