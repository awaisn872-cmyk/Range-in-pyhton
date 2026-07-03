# range(start?,stop,step?)

print(range(10))

seq=range(5)   # range(stop)
for i in seq:
    print(i)
    
seq=range(1,5)   # range(start, stop)
for i in seq:
    print(i)
    
seq=range(2,10,2)   # range(start,stop,step)
for i in seq:
    print(i)
    
# print all even number between 1 to 100

for i in range(2,101,2) :
    print(i)   
    
# print all odd number between 1 to 100

for i in range(1,100,2) :
    print(i)   
    
# print number from 1 to 100
for i in range(1,101):
    print(i)    
    
# print number from 100 to 1
for i in range(100,0,-1):
    print(i)        
    
# print multiplicationa table of n number
n=int(input("Enter number: "))

for i in range(1,11):
    print(n*i)
    
    
# pass
for i in range(5):
    pass

if(i>5):
    pass

print("some usefull code are done")    
    