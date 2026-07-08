from db import get_connection


def add_sale():

    conn = get_connection()
    cursor = conn.cursor()

    veg_id = int(input("Enter vegetable ID: "))
    quantity = int(input("Enter selling quantity: "))
    selling_price = float(input("Enter selling price: "))
    sale_date = input("Enter sale date (YYYY-MM-DD): ")

    # Check available stock
    check_stock = """
    SELECT quantity FROM vegetable
    WHERE veg_id = %s
    """

    cursor.execute(check_stock, (veg_id,))
    stock = cursor.fetchone()

    if stock and stock[0] >= quantity:

        # Insert sale
        query = """
        INSERT INTO sales
        (veg_id, quantity, selling_price, sale_date)
        VALUES (%s,%s,%s,%s)
        """

        values = (
            veg_id,
            quantity,
            selling_price,
            sale_date
        )

        cursor.execute(query, values)

        # Reduce stock
        update_stock = """
        UPDATE vegetable
        SET quantity = quantity - %s
        WHERE veg_id = %s
        """

        cursor.execute(update_stock, (quantity, veg_id))

        conn.commit()

        print("Sale added and stock updated successfully")

    else:
        print("Insufficient stock")

    cursor.close()
    conn.close()
def view_sales():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT
        sales.sale_id,
        vegetable.veg_name,
        sales.quantity,
        sales.selling_price,
        sales.sale_date
    FROM sales
    JOIN vegetable
    ON sales.veg_id = vegetable.veg_id
    """

    cursor.execute(query)

    sales = cursor.fetchall()

    print("----- Sales History -----")

    for sale in sales:
        print(sale)

    cursor.close()
    conn.close()