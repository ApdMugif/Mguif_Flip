# import mysql.connector
# conn = mysql.connector.connect(host='localhost',port=3306,user='root',password='admin')
# # conn = mysql.connector.connect(host='localhost',port=3306,user='root',password='admin',database='sample')
# cur = conn.cursor(print("Connection Sucess")) #Cursor Object Initialization
# cur.execute('CREATE DATABASE mguif')
# cur.execute("SHOW DATABASES")
# for x in cur:
#   print(x)
# cur.execute('CREATE TABLE STUDENT(student_id INT, student_name VARCHAR(100),student_email VARCHAR(225))')


# import mysql.connector
# conn = mysql.connector.connect(host='172.25.10.91',port=3306,user='root',password='Root@123')
# cur = conn.cursor(print("Connection Sucess")) #Cursor Object Initialization
# cur.execute('CREATE DATABASE mguif')
# cur.execute("SHOW DATABASES")
# for x in cur:
#   print(x)