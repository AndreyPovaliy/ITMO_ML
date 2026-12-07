import pandas as pd
import psycopg2

con = psycopg2.connect(
    host="localhost",
    dbname="demo",
    user="andreypovaliy",
    password="password",
    port=5432,
)

df = pd.read_sql("SELECT * FROM bookings.aircrafts_data;", con)
print(df)

con.close()