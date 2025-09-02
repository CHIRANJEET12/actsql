import mysql.connector
import sys

class DBHELPER:

    def __init__(self):
        try:
            self.conn = mysql.connector.connect(host="localhost", user="root", password="", database="fliplogin")

            self.mycur = self.conn.cursor()
        except Exception as e:
            print("Error occured", e)
            sys.exit(1000)
        else:
            print("Connected to Database")

    def register(self,name,email,password):
        try:
            query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
            values = (name, email, password)
            self.mycur.execute(query, values)
            
            self.conn.commit()
        except:
            return -1
        else:
            return 1
        
    def search(self,email,password):
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        value = (email, password)
        self.mycur.execute(query,value)
        data = self.mycur.fetchall()
        
        return data