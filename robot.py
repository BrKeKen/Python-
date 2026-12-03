""" for box in range (1,5):
    print(box,"Box")
    for product in range(1,6):
        if product == 5:
           print("Box is full")
        else:
           print(product,"Product is added to the box")
           continue
 """
i = int(input("Enter the step for emergency stop: "))
for robot in range (1,11):
       num=int(input("Enter the number of steps for the robot: "))
       if i == num:
           print("Emergency stop activated")
           break       
       else:
           print(robot,"step has been taken")
           continue   