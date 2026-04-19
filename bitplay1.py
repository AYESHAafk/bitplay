def count(n):
    ones=0
    zero=0

    while n:
        if (n & 1)==1:
            ones+=1
        else:
            zero+=1
        n>>=1
    
    print(f"ones: {ones} and zroes: {zero}")

n=int(input("enter any number"))

count(n)