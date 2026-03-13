import pymysql
db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "",
    "database": "MIWa",
    "port": 3306
}
try:
    conn = pymysql.connect(**db_config)
    print("Database Connection Successful")
    with conn.cursor() as cursor:
        cursor.execute("SHOW TABLES LIKE 'places'")
        if cursor.fetchone():
            print("Table 'places' exists")
            cursor.execute("SELECT COUNT(*) FROM places")
            print(f"Row count: {cursor.fetchone()[0]}")
        else:
            print("Table 'places' NOT FOUND")
    conn.close()
except Exception as e:
    print(f"Error: {e}")
