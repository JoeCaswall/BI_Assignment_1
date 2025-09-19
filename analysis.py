import sqlite3

con = sqlite3.connect('deliveries.db')
cur = con.cursor()
res = cur.executescript("""
    BEGIN;
    SELECT MIN(ROWID);
    FROM deliveries;
    GROUP_BY
""")

table = res.fetchall()
list = [entry[0] for entry in table] # Flatten list of tuples
for x in range(5):
    print(table[x])

con.close()