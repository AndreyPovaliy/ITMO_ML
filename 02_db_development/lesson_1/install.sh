
# запустить postgresql@16
brew services start postgresql@16

# запустить проверить запуск
brew services list
# Name          Status  User          File
# mysql         stopped andreypovaliy ~/Library/LaunchAgents/homebrew.mxcl.mysql.plist
# ollama        none
# postgresql@14 none
# postgresql@16 started andreypovaliy ~/Library/LaunchAgents/sh.brew.postgresql@16.plist

# список существующих баз данных
psql -h 127.0.0.1 -l


# запустить скрипт sql
psql -h localhost -d postgres -U andreypovaliy -f 02_db_development/lesson_1/demo-medium-20170815.sql

# переключиться на demo
psql -h localhost -d demo


# запуск запроса SQL с выводом результата в файл 
psql demo -c 'SELECT * FROM bookings.aircrafts_data;' > ./02_db_development/lesson_1/outpudata.txt