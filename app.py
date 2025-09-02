import sys
from mydb import DBHELPER
class Flipkart:

    def __init__(self):
        #connect db
        self.db = DBHELPER()
        self.menu()

    def menu(self):
        user_input = input("Enter 1 to register , 2 to login and 3 to do anything else.")

        if user_input == "1":
            print("Hello")
            self.register()
        elif user_input == "2":
            print("World")
            self.login()
        else:
            sys.exit(1000)

    def register(self):
        name = input("Enter the name")
        email = input("Enter the email")
        password = input("Enter the password")

        response = self.db.register(name,email,password)

        if response:
            print("User registered succesfully")
        else:
            print("Error")
    
    def login(self):
        email = input("Enter the email")
        password = input("Enter the password")

        resp = self.db.search(email,password)

        if len(resp) == 0:
            print("Incorrect credentials")
            self.login()
        else:
            print("Hello",resp[0][1])

if __name__ == "__main__":
    Flipkart()