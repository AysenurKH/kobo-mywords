import sqlite3
import read_sqlite
import pandas as pd

connection = sqlite3.connect("C:\\Users\\Aysenur\\Desktop\\Kobo My Words\\python version\\KoboReader.sqlite")

table = pd.read_sql_query("SELECT * FROM sqlite_master WHERE type='table';", connection)

ratings = pd.read_sql_query("SELECT * FROM sqlite_master WHERE tbl_name='WordList';", connection)

print("before table")
print(table)
print("after table")



print(ratings)

connection.close()