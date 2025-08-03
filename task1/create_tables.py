import psycopg2

try:
    conn = psycopg2.connect(
        dbname="***",
        user="***",
        password="***",
        host="***",
        port="***"
    )
    
    cur = conn.cursor()
    
    with open('tables.sql', 'r') as f:
        sql_script = f.read()

    commands = sql_script.split(';')
    for command in commands:
        cmd = command.strip()
        if cmd:
            cur.execute(cmd)
    
    conn.commit()

except Exception as e:
    print("Щось пішло не так:", e)
finally:
    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()