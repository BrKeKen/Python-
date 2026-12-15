""" M={"Anita","Dipa","Shipa","Lalan"}
S={"Dipa","Anish","Lalan","Ram"}
in_both= M.intersection(S)
print("Students in both clubs:",in_both) 
x=input("Enter:")
print(x*2)"""

#Create a dictionary with two key and two respective values use the direct method to access the value and get method to access the key not present in dictionary. Evalue the differences.


# Accessing value using direct method
""" print("Name:", dictionary["name"]) 
print("Caste:", dictionary["caste"])

#Using get to get the value
print("name", dictionary.get("name"))
print("caste", dictionary.get("caste"))

print("age", dictionary.get("age")) """
dictionary = [{"name": "Kalu","attempt": 10},
              {"name": "Diwash","attempt": 200}]
for count in dictionary:
    if count["attempt"]>100:
        print(count["name"], "has a suspicious attempt")
    else:
        print(count["name"],"has no suspicious attempts")