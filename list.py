""" students = ["ishan", "sushant", "prem", "saron", "bibash"]
print(students)
students.insert(1,"diwash")
students[2] = "sabin"
print(students)
students.remove("saron")
students.pop(0)
print(students) """
""" 
i = int(input("Enter the step for emergency stop: "))
j=int(input("Enter the other emergency stop: "))
stops=[i]
stops.append(j)
for robot in range (1,11):
       num=int(input("Enter the number of steps for the robot: "))
       if stops[0] == num or stops[1] == num:
           print("Emergency stop activated")
           break       
       else:
           print(robot,"step has been taken")
           continue    """

""" emergency= []
for i in range(2):
    stop=int(input("Enter the step for emergency stop: "))
    emergency.append(stop)
for i in range(11):
    num=int(input("Enter the number of steps for the robot: "))
    if num in emergency:
        print("Emergency stop activated")
        break
    else: 
        print(num,"step has been taken")
 
"""

""" a=[4, 2, 4, 1, 2, 4]
print(set(a)) """
""" 
dict ={"publisher": "Harry Potter", "author": "J.K. Rowling", "year": 1997}
dict["year"] = 1998
dict["publisher"] = "Bloomsbury"
print(dict) """

""" 
scores = [88,45,72,95,60,38,81]
pass_count=0
fail_count=0
for i in scores:
    if i >=50:
        print(i,"is a pass")
        pass_count += 1
    else:
        print(i,"is a fail")
        fail_count +=1

print("Number of students who passed:", pass_count)
print("Number of students who failed:", fail_count) """
