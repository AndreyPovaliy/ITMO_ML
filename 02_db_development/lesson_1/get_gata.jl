using Postgres, DBInterface, DataFrames


conn = DBInterface.connect(
    Postgres.Connection,
    "host=localhost port=5432 dbname=demo user=andreypovaliy password=password"
)


df = DBInterface.execute(conn, "SELECT * FROM bookings.aircrafts_data;") |> DataFrame
show(df)


DBInterface.close!(conn)