import mysql.connector
from datetime import datetime

# ---------------- DB CONNECTION ----------------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Chinni@6293",
        database="restaurant"
    )

# ---------------- VIEW MENU ----------------
def view_menu():
    db = connect_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM menu")
    items = cur.fetchall()

    print("\n------ MENU ------")
    for item in items:
        print(f"{item[0]}. {item[1]} - ₹{item[2]}")
    db.close()

# ---------------- PLACE ORDER ----------------
def place_order():
    db = connect_db()
    cur = db.cursor()

    try:
        cur.execute("START TRANSACTION")

        cur.execute("INSERT INTO orders VALUES ()")
        order_id = cur.lastrowid

        while True:
            view_menu()
            menu_id = int(input("Enter Menu ID: "))
            qty = int(input("Enter Quantity: "))

            cur.execute(
                "INSERT INTO order_items (order_id, menu_id, quantity) VALUES (%s,%s,%s)",
                (order_id, menu_id, qty)
            )

            choice = input("Add more items? (y/n): ")
            if choice.lower() != 'y':
                break

        db.commit()
        print("\n✅ Order placed successfully!")
        generate_bill(order_id)

    except:
        db.rollback()
        print("❌ Order failed")

    db.close()

# ---------------- BILL GENERATION ----------------
def generate_bill(order_id):
    db = connect_db()
    cur = db.cursor()

    query = """
    SELECT m.item_name, m.price, oi.quantity,
           (m.price * oi.quantity) AS total
    FROM order_items oi
    JOIN menu m ON oi.menu_id = m.menu_id
    WHERE oi.order_id = %s
    # """
    cur.execute(query, (order_id,))
    items = cur.fetchall()

    print("\n------ BILL ------")
    grand_total = 0
    for item in items:
        print(f"{item[0]} x {item[2]} = ₹{item[3]}")
        grand_total += item[3]

    print("------------------")
    print(f"Grand Total: ₹{grand_total}")
    db.close()

# ---------------- STAFF LOGIN ----------------
def staff_login():
    user = input("Username: ")
    pwd = input("Password: ")

    db = connect_db()
    cur = db.cursor()

    cur.execute(
        "SELECT * FROM staff WHERE username=%s AND password=%s",
        (user, pwd)
    )

    if cur.fetchone():
        print("\n✅ Login Successful")
        staff_menu()
    else:
        print("\n❌ Invalid Credentials")

    db.close()

# ---------------- STAFF MENU ----------------
def staff_menu():
    while True:
        print("\n1. Add Menu Item")
        print("2. View Menu")
        print("3. Logout")

        ch = input("Enter choice: ")

        if ch == '1':
            add_menu_item()
        elif ch == '2':
            view_menu()
        else:
            break

# ---------------- ADD MENU ITEM ----------------
def add_menu_item():
    name = input("Item Name: ")
    price = float(input("Price: "))

    db = connect_db()
    cur = db.cursor()

    cur.execute(
        "INSERT INTO menu (item_name, price) VALUES (%s,%s)",
        (name, price)
    )
    db.commit()
    print("✅ Item added")
    db.close()

# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n==== RESTAURANT SYSTEM ====")
        print("1. Customer")
        print("2. Staff")
        print("3. Exit")

        ch = input("Enter choice: ")

        if ch == '1':
            place_order()
        elif ch == '2':
            staff_login()
        else:
            break

main()