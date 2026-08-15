import math
def Triangle():
    a=int(input("Enter a value of a: "))
    b=int(input("Enter a value of b: "))
    c=int(input("Enter a value of c: "))
    if((a+b)>c and (b+c)>a and (a+c)>b):
        s=(a+b+c)/2
        Area =math.sqrt(s*(s-a)*(s-b)*(s-c))
        print("The area of this Triangle is: ",Area)
    else:
        print("Triangle is not possible")
Triangle()