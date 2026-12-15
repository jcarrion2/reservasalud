import sqlalchemy


def prueba_regla_sql(numero: int):
    consulta = f"SELECT {numero}"
    return sqlalchemy.text(consulta)
