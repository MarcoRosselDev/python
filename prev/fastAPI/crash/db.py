import psycopg

def get_data():
    data = []
    # Connect to an existing database
    with psycopg.connect("dbname=verb_conjugator user=postgres host=localhost port=5001 password=pol.123.pol") as conn:

        # Open a cursor to perform database operations
        with conn.cursor() as cur:

            # Query the database and obtain data as Python objects.
            cur.execute("SELECT * FROM verbs")
            print(cur.fetchone())

            for record in cur:
                data.append(record)
                #print(record)

            #print({"data": data})
            return data

# como manejar las excepciones fuera del with
def get_controlado(name:str):
    data = []
    try:
        with psycopg.connect("dbname=verb_conjugator user=postgres host=localhost port=5001 password=pol.123.pol") as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM verbs WHERE infinitive=%s", (name,))
            # se hace commit automatico si todo bien y tambien sale
                for result in cur:
                    data.append(result)
        return data
    except psycopg.errors.NotNullViolation as e:
        print(f"Falta un campo obligatorio: {e}")
        return False

    except psycopg.OperationalError as e:
        # Problemas de conexión: host caído, credenciales malas, etc.
        print(f"No se pudo conectar a la base de datos: {e}")
        return False

    except psycopg.Error as e:
        # Atrapa cualquier otro error de psycopg
        print(f"Error de base de datos: {e}")
        return False

def get_bi_id(id_verb: int):
    data = []
    try:
        with psycopg.connect("dbname=verb_conjugator user=postgres host=localhost port=5001 password=pol.123.pol") as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM verbs WHERE id=%s", (id_verb,))
                for result in cur:
                    data.append(result)
        return data
    except psycopg.errors.NotNullViolation as e:
        print(f"Falta un campo obligatorio: {e}")
        return False
    
    except psycopg.OperationalError as e:
        # Problemas de conexión: host caído, credenciales malas, etc.
        print(f"No se pudo conectar a la base de datos: {e}")
        return False

    except psycopg.Error as e:
        # Atrapa cualquier otro error de psycopg
        print(f"Error de base de datos: {e}")
        return False