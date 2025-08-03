import psycopg2
from faker import Faker
import random

fake = Faker()

try:
    conn = psycopg2.connect(
        dbname="***",
        user="***",
        password="***",
        host="***",
        port="***"
    )

    cur = conn.cursor()

    for _ in range(10):
        fullname = fake.name()
        email = fake.unique.email()
        cur.execute("INSERT INTO users (fullname, email) VALUES (%s, %s) ON CONFLICT (email) DO NOTHING", (fullname, email))
    
    statuses = ['new', 'in progress', 'completed']

    for status in statuses:
        cur.execute("INSERT INTO status (name) VALUES (%s) ON CONFLICT (name) DO NOTHING", (status,))

    cur.execute("SELECT id FROM users")
    user_ids = [row[0] for row in cur.fetchall()]

    cur.execute("SELECT id FROM status")
    status_ids = [row[0] for row in cur.fetchall()]

    for _ in range(20):
        title = fake.sentence(nb_words=6)
        description = fake.text(max_nb_chars=200)
        status_id = random.choice(status_ids)
        user_id = random.choice(user_ids)
        cur.execute("""
            INSERT INTO tasks (title, description, status_id, user_id)
            VALUES (%s, %s, %s, %s)
        """, (title, description, status_id, user_id))

    conn.commit()
    print("Базу даних успішно заповнено!")

except Exception as e:
    print("Щось пішло не так:", e)
finally:
    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()