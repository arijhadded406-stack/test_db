def get_product_stock(product_name):
    conn =mysql.connector("stock.db")
    cursor = conn.cursor()
    cursor.execute("SELECT quantity FROM products WHERE name=?", (product_name,))
    result = cursor.fetchone()
    conn.close()
    return f"Le stock pour {product_name} est de {result[0]}" if result else "Produit non trouvé."


def get_product_price(product_name):
    conn = mysql.connector("stock.db")
    cursor = conn.cursor()
    cursor.execute("SELECT price FROM products WHERE name=?", (product_name,))
    result = cursor.fetchone()
    conn.close()
    return f"Le prix de {product_name} est de {result[0]}" if result else "Produit non trouvé."

  