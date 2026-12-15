from sqlalchemy import text


def prueba_regla_sql():
    numero = 1
    return text(f"SELECT {numero}")
