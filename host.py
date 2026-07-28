import psycopg2 #type: ignore

def table_creation():
    try:
        conn = psycopg2.connect(
        dbname='outliers',
        user='postgres',
        host='10.10.10.7',
        password='504777223')

        print('conexão efetuada!')

        with conn.cursor() as cursor:
            cursor.execute('''
            CREATE TABLE IF NOT EXISTS products(
            id SERIAL PRIMARY KEY,
            name VARCHAR(250) NOT NULL,
            price DECIMAL NOT NULL,
            accuracy NUMERIC(10, 2),
            platform VARCHAR(10) NOT NULL,
            link TEXT
            )
            ''')

            conn.commit()
        
        conn.close()

        
    except Exception as e:
        print(f'não deu, Erro: {e}')


def adicionar_produto(nome, preco, accuracy, link):

    conn = psycopg2.connect(
    dbname='outliers',
    user='postgres',
    host='10.10.10.7',
    password='504777223')

    with conn.cursor() as cursor:
        cursor.execute('''
        INSERT INTO products (name, price, accuracy, platform, link) VALUES(
        %s, %s, %s, %s, %s);
        ''', (nome, preco, accuracy, 'ML', link))

    conn.commit()
    cursor.close()