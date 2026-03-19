import sqlite3

#connect to Sqlite
connection = sqlite3.connect("employee.db")

#Create a cursor object to insert record ,create table
cursor=connection.cursor()

##create the table 
table_info="""
Create table EMPLOYEE(EMP_NAME VARCHAR(25),EMP_ID VARCHAR(25),
DESIGNATION VARCHAR(25),EMP_AGE INT );
"""
# cursor.execute(table_info)

 ## insert few records
cursor.execute("""Insert into EMPLOYEE values('Satish','XY012','NLP Engineer',28)""")
cursor.execute("""Insert into EMPLOYEE values('Aditya','XY014','Data Engineer',35)""")
cursor.execute("""Insert into EMPLOYEE values('Akshay','XY013','Data Scientist',32)""")
cursor.execute("""Insert into EMPLOYEE values('Sanket','XY015','Cloud Engineer',35)""")
cursor.execute("""Insert into EMPLOYEE values('Vijay','XY012','ML Engineer',35)""")

##dei

print("The inserted records are: ")
data=cursor.execute('''Select * from EMPLOYEE''')
for row in data:
    print(row)

connection.commit()
connection.close()


