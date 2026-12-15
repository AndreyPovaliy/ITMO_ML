-- создать базу
CREATE DATABASE "ApressFinancial"
    WITH
    OWNER = andreypovaliy
    ENCODING = 'UTF8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = 1
    IS_TEMPLATE = False;
-- создать схему
CREATE SCHEMA IF NOT EXISTS "TransactionDetails"
    AUTHORIZATION  andreypovaliy;