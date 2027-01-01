import sqlite3
import os

# Get the directory where database.py is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Database path
DB_PATH = os.path.join(BASE_DIR, 'LoginData.db')

connection = sqlite3.connect(DB_PATH) #Creats the connection to an SQLite Database
cursor = connection.cursor() #cursor to excute SQL command

cmd1 = """CREATE TABLE IF NOT EXISTS USERS(first_name varchar(50),
                                        last_name varchar(50),
                                        email varchar(50) primary key,
                                        password varchar(50) not null)""" 
cursor.execute(cmd1) #This executes the command

<<<<<<< Updated upstream
=======
cmd2 = """CREATE TABLE IF NOT EXISTS SAVE_INCOME(email varchar(50),
                                                income REAL NOT NULL,
                                                FOREIGN KEY(email) REFERENCES USERS(email))"""
>>>>>>> Stashed changes

connection.commit()
connection.close()
# # cmd2 = """INSERT INTO USERS(first_name, last_name, email, password)values('umer', 'ansari', 'ansariumerr@gmail.com', 'a')"""
# # cursor.execute(cmd2)
# # connection.commit() #Saves the changes in DB

<<<<<<< Updated upstream
# asw = cursor.execute("SELECT * FROM USERS").fetchall()
# for i in asw:
#     print(i)
=======

connection.commit()
# connection.close()
# cmd2 = """INSERT INTO USERS(first_name, last_name, email, password)values('umer', 'ansari', 'ansariumerr@gmail.com', 'a')"""
# cursor.execute(cmd2)
# connection.commit() #Saves the changes in DB

asw = cursor.execute("SELECT * FROM SAVE_INCOME").fetchall()
for i in asw:
    print(i)  
>>>>>>> Stashed changes
