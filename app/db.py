import mysql.connector

def connect(user, password):
    try:
        return mysql.connector.connect(
            host="localhost",
            user=user,
            password=password,
            port=3306
        )
    except Exception as e:
        print("ERROR MYSQL:", e)
        return None

