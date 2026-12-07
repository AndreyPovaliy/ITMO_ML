library(DBI)
library(RPostgres)

con <- dbConnect(
  RPostgres::Postgres(),
  host = "localhost",     
  dbname = "demo",         
  user = "andreypovaliy",
  password = "password",
  port = 5432             
)


df <- dbGetQuery(con, "SELECT * FROM bookings.aircrafts_data;")
print(df)