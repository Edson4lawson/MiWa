import pymysql
import json
db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306
}
try:
    conn = pymysql.connect(**db_config, cursorclass=pymysql.cursors.DictCursor)
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM places")
        rows = cursor.fetchall()
        print(json.dumps(rows, indent=2, default=str))
    conn.close()
except Exception as e:
    print(f"Error: {e}")
