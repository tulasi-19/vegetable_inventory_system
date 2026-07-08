import mysql.connector
def get_connection():
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tul@si1911",
        database="vegetable_inventory"
    )
    return connection
try:
    conn = get_connection()
    print("Database connected successfully")
    conn.close()

except Exception as e:
    print("Connection failed:", e)
