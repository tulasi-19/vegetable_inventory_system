from db import get_connection
def add_vegetable():
    try:
        conn = get_connection()
        cursor = conn.cursor()

        veg_name = input("Enter vegetable name: ")
        category = input("Enter category: ")
        purchase_price = float(input("Enter purchase price: "))
        selling_price = float(input("Enter selling price: "))
        quantity = int(input("Enter quantity: "))
        unit = input("Enter unit: ")
        supplier_id = int(input("Enter supplier id: "))
        expiry_date = input("Enter expiry date (YYYY-MM-DD): ")

        query = """
        INSERT INTO vegetable
        (veg_name, category, purchase_price, selling_price, quantity, unit, supplier_id, expiry_date)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        """

        values = (
            veg_name,
            category,
            purchase_price,
            selling_price,
            quantity,
            unit,
            supplier_id,
            expiry_date
        )

        cursor.execute(query, values)
        conn.commit()

        print("Vegetable added successfully")

    except Exception as e:
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()

def view_vegetable():
    conn=get_connection()
    cursor=conn.cursor()
    query="select* from vegetable"
    cursor.execute(query)
    records=cursor.fetchall()
    print('------------vegetable list-----------')
    for row in records:
        print(row)
    cursor.close()
    conn.close()
def search_vegetable():
     conn=get_connection()
     cursor=conn.cursor()
     veg_name=input("Enter vegetable to search: ")
     query="select* from vegetable where veg_name=%s"
     cursor.execute(query,(veg_name,))
     record=cursor.fetchone()
     if record:
         print("vegetable Found: ")
         print(record)
     else:
         print("vegetable not found")
     cursor.close()
     conn.close()
def update_vegetable():
    conn=get_connection()
    cursor=conn.cursor()
    veg_id=int(input("Enter vegetable Id to Update: "))
    new_price=float(input("Enter new selling price: "))
    new_quantity=int(input("Enter new quantity: "))
    query="""
    update vegetable SET selling_price=%s,quantity=%s
    WHERE veg_id=%s   
    """
    cursor.execute(query,(new_price,new_quantity,veg_id))
    conn.commit()
    if cursor.rowcount>0:
        print("vegetable updated successfully.")
    else:
        print("vegetable ID not found.")
    cursor.close()
    conn.close()
def delete_vegetable():
    conn=get_connection()
    cursor=conn.cursor()
    veg_id=int(input('Enter the vegetable id to delete: '))
    query="Delete from vegetable where veg_id=%s"
    cursor.execute(query,(veg_id,))
    conn.commit()
    if cursor.rowcount>0:
        print('Vegetable deleted successfully')
    else:
        print('vegetable  ID not found')
    cursor.close()
    conn.close()
