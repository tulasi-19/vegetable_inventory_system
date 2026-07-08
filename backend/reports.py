from db import get_connection


def stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT veg_id, veg_name, quantity, unit
    FROM vegetable
    """

    cursor.execute(query)

    stocks = cursor.fetchall()

    print("\n----- Current Stock Report -----")

    for stock in stocks:
        print(stock)

    cursor.close()
    conn.close()
def low_stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    limit = int(input("Enter minimum stock level: "))

    query = """
    SELECT veg_id, veg_name, quantity, unit
    FROM vegetable
    WHERE quantity <= %s
    """

    cursor.execute(query, (limit,))

    low_stock = cursor.fetchall()

    print("----- Low Stock Alert -----")

    if low_stock:
        for item in low_stock:
            print(item)
    else:
        print("No low stock items")

    cursor.close()
    conn.close()
def low_stock_report():

    conn = get_connection()
    cursor = conn.cursor()

    limit = int(input("Enter minimum stock level: "))

    query = """
    SELECT veg_id, veg_name, quantity, unit
    FROM vegetable
    WHERE quantity <= %s
    """

    cursor.execute(query, (limit,))

    low_stock = cursor.fetchall()

    print("----- Low Stock Alert -----")

    if low_stock:
        for item in low_stock:
            print(item)
    else:
        print("No low stock items")

    cursor.close()
    conn.close()

def total_sales_report():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT
        SUM(quantity) AS total_quantity_sold,
        SUM(quantity * selling_price) AS total_sales_amount
    FROM sales
    """

    cursor.execute(query)
    result = cursor.fetchone()

    print("\n----- Total Sales Report -----")
    print("Total Quantity Sold :", result[0] if result[0] else 0)
    print("Total Sales Amount  :", result[1] if result[1] else 0)

    cursor.close()
    conn.close()
def total_purchase_report():
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT
        SUM(quantity) AS total_quantity_purchased,
        SUM(price) AS total_purchase_amount
    FROM purchase
    """

    cursor.execute(query)
    result = cursor.fetchone()

    print("\n----- Total Purchase Report -----")
    print("Total Quantity Purchased :", result[0] if result[0] else 0)
    print("Total Purchase Amount    :", result[1] if result[1] else 0)

    cursor.close()
    conn.close()
def profit_report():
    conn = get_connection()
    cursor = conn.cursor()

    sales_query = """
    SELECT SUM(quantity * selling_price)
    FROM sales
    """

    purchase_query = """
    SELECT SUM(price)
    FROM purchase
    """

    cursor.execute(sales_query)
    total_sales = cursor.fetchone()[0] or 0

    cursor.execute(purchase_query)
    total_purchase = cursor.fetchone()[0] or 0

    profit = total_sales - total_purchase

    print("----- Profit Report -----")
    print("Total Sales    :", total_sales)
    print("Total Purchase :", total_purchase)
    print("Profit         :", profit)

    cursor.close()
    conn.close()