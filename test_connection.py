import psycopg2

try:
    psycopg2.connect(
        dbname='outliers',
        user='postgres',
        host='10.10.10.7',
        password='504777223'
    )

    print('conexão efetuada')

except: print('conexão não efetuada')