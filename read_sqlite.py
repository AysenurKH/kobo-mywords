import sqlite3
import read_sqlite
import pandas as pd

connection = sqlite3.connect("C:\\Users\\Aysenur\\Desktop\\Kobo My Words\\python version\\KoboReader.sqlite")

cursor = connection.cursor()
