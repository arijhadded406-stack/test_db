import mysql.connector

# connexion à la base
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="0000",
    port=3306,
   database="sakila"
)

print("Connexion réussie")

cursor = conn.cursor()

# requête sur la table messages
cursor.execute("SELECT * FROM categorie") 

results = cursor.fetchall()

for row in results:
    print(row)

cursor.close()
conn.close()