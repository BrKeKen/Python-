""" #tasks
book = {"title":"The Great Gatsby", "author":"F. Scott Fitzgerald", "year":1925, "pages":291}
print("title",book.get("title"))
print("author",book.get("author"))
print("year",book.get("year"))
print("pages",book.get("pages"))
print(book.get("price","Price not available")) """
""" 
student={'name': 'Sam', 'grade': 'B', 'score':75}
student['score'] = 90
student.update({'passed': True})
student.pop('grade')
print(student) """

""" prices = {'apple': 50, 'banana': 20, 'mango':80 , 'grapde': 120}
for price in prices:
    print(price,"costs",prices[price]) """

""" numbers = [3,8,15,22,7,44,6,11,19,30]
even_num = []
odd_num = []
for num in numbers:
    if num % 2 ==0:
        even_num.append(num)
    else:
        odd_num.append(num)
print(even_num)
print(odd_num) """
""" list = [3,4,5,6,7]
length = len(list)
sum = 0
for num in list:
    sum = sum + num
avg = sum / length
print(avg) """
dict = [{"name":"rita","username":21033,"ticket-status":3,"status":"active"},
            {"name":"sita","username":21034,"ticket-status":0,"status":"active"},
            {"name":"hari","username":21035,"ticket-status":1,"status":"active"}]
for ticket in dict:
     if ticket["ticket-status"]>=3:
          print(ticket["name"],"'s ticket is no longer valid")
          ticket["status"]="blocked"
     else:
        valid=3-ticket["ticket-status"] 
        print(ticket["name"],"'s ticket is still valid for",valid,"times")
print(dict)
        