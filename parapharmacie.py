import mysql.connector

class ParapharmacieDB:
    def __init__(self, host, user, password, database):
        self.conn = mysql.connector.connect(
            host=host,
            user=user,
            password="0000",
            port=3306,
            database="sakila"
        )
        self.cursor = self.conn.cursor()

    def close(self):
        self.conn.close()

    def get_categories(self):
        self.cursor.execute("SELECT * FROM categorie")
        categories = self.cursor.fetchall()
        print("📂 Liste des catégories :")
        for cat in categories:
            print(f"ID: {cat[0]}, Nom: {cat[1]}")
        return categories

    def get_produits(self):
        self.cursor.execute("""
            SELECT p.id_produit, p.nom_produit, p.prix, p.quantite, c.nom_categorie
            FROM produit p
            LEFT JOIN categorie c ON p.id_categorie = c.id_categorie
        """)
        produits = self.cursor.fetchall()

        print("📦 Liste des produits :")
        for p in produits:
            print(f"ID: {p[0]}, Nom: {p[1]}, Prix: {p[2]}, Qté: {p[3]}, Catégorie: {p[4]}")
        
        return produits