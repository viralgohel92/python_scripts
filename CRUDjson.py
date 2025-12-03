import json
import os

file = "contactbook.json"

# load and save function for crud operation
def load_data():
    if not os.path.exists(file):
        return []
    with open(file,"r") as f :
        return json.load(f)

def save_data(data):
    with open(file,"w") as f :
        json.dump(data,f,indent=4)

# create a contact

def create_contact():
    name = input("enter a name : ").lower()
    phone = input("enter a phone number :")
    if len(phone)!=10:
        print("invalid contact number size")
        return
    
    if phone.isdigit():
        data = load_data()
        if data:
            for contact in data:
                if contact["phone"]==phone:
                    print("phone no is already exist")
                    return
        
        data.append({"name":name,"phone":phone})
        save_data(data)
        print("contact added ")

# view contacts 

def view_contact():
     data = load_data()
     if not data:
         print("contact book is empty ")

     else:
         for i,contact in enumerate(data,start=1):
             print("----------------------------")
             print(f"{i} name : {contact['name']}")
             print(f"phone :{contact['phone']}")
             print("----------------------------")

# update name and contact 

def update_contact():
   
    data = load_data()
    if data:
     name = input("enter a name to upadate: ").lower()
     for contact in data:
        if contact["name"]==name:
            new_name = input("enter a new name :").lower()
            contact["name"] = new_name
            new_phone = input("enter a new phone number :")
            if len(new_phone)!=10 :
                print("invalid contact number size")
                return
            if new_phone.isdigit():
                contact["phone"] = new_phone
        else :
            print("name not found")
            return
     save_data(data)
     print("contact updated ")          

    else:
        print("book is empty ")
    

# delete contact

def delete_contact():
    
    data = load_data()
    if data:
     name = input("enter a name to delete contact : ").lower()
     for contact in data:
        if contact["name"]==name:
            data.remove(contact)
            save_data(data)
            print("contact deleted successfully")
        else:
            print("name not found")
            return   
    else:
        print("book is empty ")
     
            

while True:
    print('''
    --------------------------------
        select operation :
        1.create a contact
        2.view contacts 
        3.update a contact 
        4.delete a contacts 
        5.exit
     ------------------------------     
          ''')
    
    ch = int(input("choose operation :"))

    match ch:
        case 1:
            create_contact()
        case 2:
            view_contact()
        case 3:
            update_contact()
        case 4:
            delete_contact()
        case 5:
            break