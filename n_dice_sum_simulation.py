import random
frequency={}

choice=int(input("ENTER NUMBER:"))
for count in range(choice,6*choice+1):
    frequency[count]=0






def simulation():
    numbers=[]
    for count in range(choice):
        
        roll=random.randint(1,6)
        numbers.append(roll)
        if len(numbers)==choice:
            
            total=sum(numbers)
        
    return total

trials=1
while trials<=1000000:
    a=simulation()
    frequency[a]=frequency[a]+1
    trials=trials+1
for key in frequency:
    print("SUM:", key)
    print("COUNT:",frequency[key])
    print(f"EXPERIMENTAL PROBABILITY: {frequency[key]/(trials-1):.2%}")

    

print("PRESS ENTER TO EXIT:")
b=input(" ")

    
    
    


        

