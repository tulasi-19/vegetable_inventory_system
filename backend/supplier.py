from db import get_connection
def add_supplier():
    conn=get_connection()
    cursor=conn.cursor()
    name=input('Enter the supplier name: ')
    phone=input('Enter the phone number: ')
    email=input('Enter the email address: ')
    address=input('Enter address: ')
    query="""
    insert into supplier  
    (supplier_name,phone,email,address) value(%s,%s,%s,%s)
    """
    values=(name,phone,email,address)
    cursor.execute(query,values)
    conn.commit()
    print("supplier added successfully")
    cursor.close()
    conn.close()
def view_suppliers():
    conn=get_connection()
    cursor=conn.cursor()
    query='select* from supplier'
    cursor.execute(query)
    suppliers=cursor.fetchall()
    print('-------------view supplier--------------')
    for supplier in suppliers:
        print(supplier)
    cursor.close()
    conn.close()
def search_supplier():
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter supplier name to search: ")

    query = "SELECT * FROM supplier WHERE supplier_name = %s"

    cursor.execute(query, (name,))

    supplier = cursor.fetchone()

    if supplier:
        print("Supplier Found:")
        print(supplier)
    else:
        print("Supplier not found")

    cursor.close()
    conn.close()
def update_supplier():
    conn = get_connection()
    cursor = conn.cursor()

    supplier_id = int(input("Enter Supplier ID to update: "))

    new_phone = input("Enter new phone number: ")
    new_email = input("Enter new email: ")
    new_address = input("Enter new address: ")

    query = """
    UPDATE supplier
    SET phone=%s, email=%s, address=%s
    WHERE supplier_id=%s
    """

    values = (
        new_phone,
        new_email,
        new_address,
        supplier_id
    )

    cursor.execute(query, values)
    conn.commit()

    if cursor.rowcount > 0:
        print("Supplier updated successfully")
    else:
        print("Supplier ID not found")

    cursor.close()
    conn.close()
def delete_supplier():
    conn = get_connection()
    cursor = conn.cursor()

    supplier_id = int(input("Enter Supplier ID to delete: "))

    query = "DELETE FROM supplier WHERE supplier_id = %s"

    cursor.execute(query, (supplier_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Supplier deleted successfully")
    else:
        print("Supplier ID not found")

    cursor.close()
    conn.close()




    

