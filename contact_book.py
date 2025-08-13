import json
import os


if os.path.exists("contact.json"):
    with open("contact.json","r")as f:
        contact = json.load(f)
        print(contact)
else:
    contact = []

name    = input("Enter Name :")  
phone = input("Enter Phone Number :")

contact.append({"name":name , "Contact" : phone})

with open("contact.json","w") as f1:
    json.dump(contact,f1,indent=4)

print("\nAll contacts:")
for c in contact:
    print(f"{c['name']} - {c['Contact']}")