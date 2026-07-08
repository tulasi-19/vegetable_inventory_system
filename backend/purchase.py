from db import get_connection


def add_purchase():

    conn = get_connection()
    cursor = conn.cursor()

    veg_id = int(input("Enter vegetable ID: "))
    supplier_id = int(input("Enter supplier ID: "))
    quantity = int(input("Enter purchase quantity: "))
    price = float(input("Enter purchase price: "))
    purchase_date = input("Enter purchase date (YYYY-MM-DD): ")

    query = """
    INSERT INTO purchase
    (veg_id, supplier_id, quantity, price, purchase_date)
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        veg_id,
        supplier_id,
        quantity,
        price,
        purchase_date
    )

    cursor.execute(query, values)

    # Increase vegetable stock
    update_stock = """
    UPDATE vegetable
    SET quantity = quantity + %s
    WHERE veg_id = %s
    """

    cursor.execute(update_stock, (quantity, veg_id))

    conn.commit()

    print("Purchase added and stock updated successfully")

    cursor.close()
    conn.close()
def view_purchases():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT 
        purchase.purchase_id,
        vegetable.veg_name,
        supplier.supplier_name,
        purchase.quantity,
        purchase.price,
        purchase.purchase_date
    FROM purchase
    JOIN vegetable
    ON purchase.veg_id = vegetable.veg_id
    JOIN supplier
    ON purchase.supplier_id = supplier.supplier_id
    """

    cursor.execute(query)

    purchases = cursor.fetchall()

    print("\n----- Purchase History -----")

    for purchase in purchases:
        print(purchase)

    cursor.close()
    conn.close()