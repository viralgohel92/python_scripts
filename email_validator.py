import re

def email_validate(email):

    if("@" in email):
        name , domain = email.split("@")
        pattern = r'^\w+$'
        if re.match(pattern,name):
            if domain == "gmail.com":
                print("valid email")
            else:
                print("invalid domain")
        else:
            print("invalid pattern")
            
        
    else:
        print("email is not valid")
    
    
email = input("enter a email id : ")
email_validate(email)