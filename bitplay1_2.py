def pos(num,n):
    if num & (1<<(n-1)):
        print("\n set")
    else:
        print('\n not set')

num=int(input("enter number"))  
n=int(input('enter position'))
pos(num,n)