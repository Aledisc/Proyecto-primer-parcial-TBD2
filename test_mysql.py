import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        port=3306
    )
    print("CONEXION OK")
    conn.close()
except Exception as e:
    print("ERROR:", e)
