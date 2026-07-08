from flask import Flask, render_template, request, redirect, url_for
from backend.db import get_connection

app = Flask(__name__)


@app.route("/")
def home():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM vegetable")
    total_vegetables = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM supplier")
    total_suppliers = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM purchase")
    total_purchases = cursor.fetchone()[0]


    cursor.execute("SELECT COUNT(*) FROM sales")
    total_sales = cursor.fetchone()[0]


    cursor.close()
    conn.close()


    return render_template(
        "index.html",
        total_vegetables=total_vegetables,
        total_suppliers=total_suppliers,
        total_purchases=total_purchases,
        total_sales=total_sales
    )


# View vegetables
@app.route("/vegetables")
def vegetables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM vegetable")
    vegetables = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("vegetable.html", vegetables=vegetables)


# Add vegetable
@app.route("/add_vegetable", methods=["POST"])
def add_vegetable_web():

    veg_name = request.form["vegetable_name"]
    category = request.form["category"]
    purchase_price = request.form["purchase_price"]
    selling_price = request.form["selling_price"]
    quantity = request.form["quantity"]
    unit = request.form["unit"]
    supplier_id = request.form["supplier_id"]
    expiry_date = request.form["expiry_date"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO vegetable
    (veg_name, category, purchase_price, selling_price,
    quantity, unit, supplier_id, expiry_date)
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

    cursor.close()
    conn.close()

    return redirect(url_for("vegetables"))


# Edit vegetable page
@app.route("/edit_vegetable/<int:id>")
def edit_vegetable(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM vegetable WHERE veg_id=%s",
        (id,)
    )

    veg = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("edit_vegetable.html", veg=veg)


# Update vegetable
@app.route("/update_vegetable", methods=["POST"])
def update_vegetable_web():

    veg_id = request.form["veg_id"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE vegetable
    SET veg_name=%s,
        category=%s,
        purchase_price=%s,
        selling_price=%s,
        quantity=%s,
        unit=%s,
        supplier_id=%s,
        expiry_date=%s
    WHERE veg_id=%s
    """

    values = (
        request.form["vegetable_name"],
        request.form["category"],
        request.form["purchase_price"],
        request.form["selling_price"],
        request.form["quantity"],
        request.form["unit"],
        request.form["supplier_id"],
        request.form["expiry_date"],
        veg_id
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("vegetables"))


# Delete vegetable
@app.route("/delete_vegetable/<int:id>")
def delete_vegetable_web(id):

    conn = get_connection()
    cursor = conn.cursor()

    # Delete related sales records
    cursor.execute(
        "DELETE FROM sales WHERE veg_id=%s",
        (id,)
    )

    # Delete related purchase records
    cursor.execute(
        "DELETE FROM purchase WHERE veg_id=%s",
        (id,)
    )

    # Delete vegetable
    cursor.execute(
        "DELETE FROM vegetable WHERE veg_id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("vegetables"))



@app.route("/suppliers")
def suppliers():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM supplier")
    suppliers = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "suppliers.html",
        suppliers=suppliers
    )


# Add Supplier
@app.route("/add_supplier", methods=["POST"])
def add_supplier_web():

    supplier_name = request.form["supplier_name"]
    phone = request.form["phone"]
    email = request.form["email"]
    address = request.form["address"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO supplier
    (supplier_name, phone, email, address)
    VALUES (%s,%s,%s,%s)
    """

    cursor.execute(query, (
        supplier_name,
        phone,
        email,
        address
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("suppliers"))



# Edit Supplier
@app.route("/edit_supplier/<int:id>")
def edit_supplier(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM supplier WHERE supplier_id=%s",
        (id,)
    )

    supplier = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        "edit_supplier.html",
        supplier=supplier
    )



# Update Supplier
@app.route("/update_supplier", methods=["POST"])
def update_supplier_web():

    supplier_id = request.form["supplier_id"]

    supplier_name = request.form["supplier_name"]
    phone = request.form["phone"]
    email = request.form["email"]
    address = request.form["address"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE supplier
    SET supplier_name=%s,
        phone=%s,
        email=%s,
        address=%s
    WHERE supplier_id=%s
    """

    values = (
        supplier_name,
        phone,
        email,
        address,
        supplier_id
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("suppliers"))



# Delete Supplier
@app.route("/delete_supplier/<int:id>")
def delete_supplier_web(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM supplier WHERE supplier_id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("suppliers"))

@app.route("/purchases")
def purchases():

    conn = get_connection()
    cursor = conn.cursor()

    # Purchase list
    cursor.execute("""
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
    """)

    purchases = cursor.fetchall()

    # Get vegetables for dropdown
    cursor.execute("SELECT veg_id, veg_name FROM vegetable")
    vegetables = cursor.fetchall()

    # Get suppliers for dropdown
    cursor.execute("SELECT supplier_id, supplier_name FROM supplier")
    suppliers = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "purchases.html",
        purchases=purchases,
        vegetables=vegetables,
        suppliers=suppliers
    )
@app.route("/add_purchase", methods=["POST"])
def add_purchase_web():

    veg_id = request.form["veg_id"]
    supplier_id = request.form["supplier_id"]
    quantity = request.form["quantity"]
    price = request.form["price"]
    purchase_date = request.form["purchase_date"]


    conn = get_connection()
    cursor = conn.cursor()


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
    # Update vegetable quantity

    update_query = """
    UPDATE vegetable
    SET quantity = quantity + %s
    WHERE veg_id = %s
    """

    cursor.execute(
        update_query,
        (quantity, veg_id)
    )

    conn.commit()


    cursor.close()
    conn.close()


    return redirect(url_for("purchases"))


@app.route("/sales")
def sales():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM sales")

    sales = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "sales.html",
        sales=sales
    )
@app.route("/add_sale", methods=["POST"])
def add_sale_web():

    veg_id = request.form["veg_id"]
    quantity = request.form["quantity"]
    selling_price = request.form["selling_price"]
    sale_date = request.form["sale_date"]


    conn = get_connection()
    cursor = conn.cursor()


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


    # Reduce stock quantity
    update_query = """
    UPDATE vegetable
    SET quantity = quantity - %s
    WHERE veg_id = %s
    """


    cursor.execute(
        update_query,
        (quantity, veg_id)
    )


    conn.commit()


    cursor.close()
    conn.close()


    return redirect(url_for("sales"))


@app.route("/reports")
def reports():

    conn = get_connection()
    cursor = conn.cursor()


    # Stock report
    cursor.execute("""
    SELECT veg_id, veg_name, quantity, unit
    FROM vegetable
    """)

    stock = cursor.fetchall()


    # Low stock alert
    cursor.execute("""
    SELECT veg_name, quantity
    FROM vegetable
    WHERE quantity < 20
    """)

    low_stock = cursor.fetchall()


    # Total sales
    cursor.execute("""
    SELECT SUM(quantity * selling_price)
    FROM sales
    """)

    total_sales = cursor.fetchone()[0]


    # Total purchase
    cursor.execute("""
    SELECT SUM(quantity * price)
    FROM purchase
    """)

    total_purchase = cursor.fetchone()[0]


    if total_sales is None:
        total_sales = 0

    if total_purchase is None:
        total_purchase = 0


    profit = total_sales - total_purchase


    cursor.close()
    conn.close()

    return render_template(
        "reports.html",
        stock=stock,
        low_stock=low_stock,
        total_sales=total_sales,
        total_purchase=total_purchase,
        profit=profit
    )


if __name__ == "__main__":
    app.run(debug=True)
