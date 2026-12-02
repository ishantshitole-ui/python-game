import random
a=random.randint(1,20)
count=0
while True:
 x=int(input("enter a no (1-20):"))
 count=count+1
 if x>a:
    print("too high:")
 elif x<a:
    print("too low:")
 elif x==a:
    print("correct guess")
    print("attempts:",count)
    break
 if count==5:
    print("game over:")
    print("the no was :",a)
    break