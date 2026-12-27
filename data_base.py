import psycopg2
from psycopg2.extensions import quote_ident

conn = psycopg2.connect(dbname="metro", user="postgres", password="", host="localhost")


def quote_name(name):
    return quote_ident(name, conn)


def create_table():
    with conn, conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS cities (
                name varchar(80), location point, population int
            )
        """)


def create(table_name, **kwargs):
    if not kwargs:
        raise ValueError("Provide at least one value")

    columns = []
    placeholders = []
    for key in kwargs:
        columns.append(quote_name(key))
        placeholders.append("%s")

    table = quote_name(table_name)
    names = ", ".join(columns)
    slots = ", ".join(placeholders)
    query = f"INSERT INTO {table} ({names}) VALUES ({slots})"
    with conn, conn.cursor() as cur:
        cur.execute(query, list(kwargs.values()))


def get(table_name, where=None):
    query = f"SELECT * FROM {quote_name(table_name)}"
    values = []

    if where:
        conditions = []
        for key, value in where.items():
            if value is None:
                conditions.append(f"{quote_name(key)} IS NULL")
                continue
            conditions.append(f"{quote_name(key)} = %s")
            values.append(value)
        query += " WHERE " + " AND ".join(conditions)

    with conn, conn.cursor() as cur:
        cur.execute(query, values)
        return cur.fetchall()


def delete(table_name, where):
    if not where:
        raise ValueError("A filter is required")

    conditions = []
    values = []
    for key, value in where.items():
        if value is None:
            conditions.append(f"{quote_name(key)} IS NULL")
            continue
        conditions.append(f"{quote_name(key)} = %s")
        values.append(value)

    query = f"DELETE FROM {quote_name(table_name)} WHERE " + " AND ".join(conditions)
    with conn, conn.cursor() as cur:
        cur.execute(query, values)
        return cur.rowcount


def update(table_name, where, **kwargs):
    if not where or not kwargs:
        raise ValueError("Provide a filter and new values")

    fields = []
    conditions = []
    values = []

    for key, value in kwargs.items():
        fields.append(f"{quote_name(key)} = %s")
        values.append(value)

    for key, value in where.items():
        if value is None:
            conditions.append(f"{quote_name(key)} IS NULL")
            continue
        conditions.append(f"{quote_name(key)} = %s")
        values.append(value)

    query = f"UPDATE {quote_name(table_name)} SET " + ", ".join(fields)
    query += " WHERE " + " AND ".join(conditions)
    with conn, conn.cursor() as cur:
        cur.execute(query, values)
        return cur.rowcount


if __name__ == "__main__":
    create_table()

    # create("cities", name="hamedan", location="(34.7989, 48.5150)", population=395790)

    records = get("cities")
    print(records)

    print(get("cities", where={"name": "hamedan"}))

    # update("cities", where={"name": "hamedan"}, population=400000)

    # delete("cities", where={"name": "hamedan"})
