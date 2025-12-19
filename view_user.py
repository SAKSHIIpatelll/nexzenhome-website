import sqlite3

conn = sqlite3.connect('users.db')
c = conn.cursor()

print("Tables:")
c.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(c.fetchall())

print("\nColumns in users table:")
c.execute("PRAGMA table_info(users);")
for col in c.fetchall():
    print(col)

conn.close()
