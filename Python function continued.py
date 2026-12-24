""" def greet_user(name,greeting="Hello"):
    print(greeting + "," +name+"!")
greet_user("Alice")
greet_user("Chains","AIC") """
""" 
def marks(*number):
    print(sum(number)/len(number))
marks(90,80,70,60,50) """

def value(*list):
   return min(list),max(list)
    
smallest,largest = value(10,20,30,40,50)
print("Smallest",smallest)
print("Largest",largest)