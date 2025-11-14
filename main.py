import cx_Oracle

class RestaurantDB:
    def __init__(self):
        try:
            dsn = cx_Oracle.makedsn("localhost", 1521, service_name="xe")
            self.connection = cx_Oracle.connect(user="system", password="jyothika", dsn=dsn)
            self.cursor = self.connection.cursor()
            print("Connected to Oracle Database successfully.")
        except Exception as e:
            print("Error connecting to DB:", e)

    def create_tables(self):
        try:
            self.cursor.execute("CREATE TABLE waiterss (wid INT PRIMARY KEY, wname VARCHAR2(20))")
            print("Waiter table created.")

            self.cursor.execute("CREATE TABLE customers (cid INT PRIMARY KEY, cname VARCHAR2(20))")
            print("Customer table created.")

            self.cursor.execute("CREATE TABLE menus (id INT PRIMARY KEY, name VARCHAR2(20), price INT)")
            print("Menu table created.")

            self.cursor.execute("""
                CREATE TABLE ordern (
                    ord_no INT PRIMARY KEY,
                    wid INT,
                    cid INT,
                    id INT,
                    FOREIGN KEY (wid) REFERENCES waiterss(wid) ON DELETE CASCADE,
                    FOREIGN KEY (cid) REFERENCES customers(cid) ON DELETE CASCADE,
                    FOREIGN KEY (id)  REFERENCES menus(id) ON DELETE CASCADE
                )
            """)
            print("Order table created.")
        except Exception:
            print("Tables already exist.")

    def insert_waiter(self):
        wid = int(input("Enter waiter id: "))
        wname = input("Enter waiter name: ")

        self.cursor.execute("INSERT INTO waiterss VALUES (:1, :2)", (wid, wname))
        self.connection.commit()
        print("Inserted into waiter table.")

    def insert_customer(self):
        cid = int(input("Enter customer id: "))
        cname = input("Enter customer name: ")

        self.cursor.execute("INSERT INTO customers VALUES (:1, :2)", (cid, cname))
        self.connection.commit()
        print("Inserted into customer table.")

    def insert_menu(self):
        id = int(input("Enter menu id: "))
        name = input("Enter menu name: ")
        price = int(input("Enter menu price: "))

        self.cursor.execute("INSERT INTO menus VALUES (:1, :2, :3)", (id, name, price))
        self.connection.commit()
        print("Inserted into menu table.")

    def insert_order(self):
        ord_no = int(input("Enter order number: "))
        wid = int(input("Enter waiter id: "))
        cid = int(input("Enter customer id: "))
        id = int(input("Enter menu id: "))

        self.cursor.execute("INSERT INTO ordern VALUES (:1, :2, :3, :4)", (ord_no, wid, cid, id))
        self.connection.commit()
        print("Inserted into order table.")

    def delete_waiter(self):
        wid = int(input("Enter waiter id to delete: "))
        self.cursor.execute("DELETE FROM waiterss WHERE wid=:1", (wid,))
        self.connection.commit()
        print("Waiter deleted (if existed).")

    def delete_menu(self):
        id = int(input("Enter menu id to delete: "))
        self.cursor.execute("DELETE FROM menus WHERE id=:1", (id,))
        self.connection.commit()
        print("Menu deleted (if existed).")

    def delete_order(self):
        ord_no = int(input("Enter order number to delete: "))
        self.cursor.execute("DELETE FROM ordern WHERE ord_no=:1", (ord_no,))
        self.connection.commit()
        print("Order deleted (if existed).")

    def display_table(self, table):
        try:
            self.cursor.execute(f"SELECT * FROM {table}")
            rows = self.cursor.fetchall()
            for row in rows:
                print(row)
        except Exception as e:
            print("Error displaying table:", e)

    def menu(self):
        while True:
            print("\n--- Restaurant DBMS Menu ---")
            print("1. Create Tables")
            print("2. Insert Waiter")
            print("3. Insert Customer")
            print("4. Insert Menu")
            print("5. Insert Order")
            print("6. Delete Waiter")
            print("7. Delete Menu")
            print("8. Delete Order")
            print("9. Display Waiters")
            print("10. Display Customers")
            print("11. Display Menus")
            print("12. Display Orders")
            print("13. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1: self.create_tables()
            elif choice == 2: self.insert_waiter()
            elif choice == 3: self.insert_customer()
            elif choice == 4: self.insert_menu()
            elif choice == 5: self.insert_order()
            elif choice == 6: self.delete_waiter()
            elif choice == 7: self.delete_menu()
            elif choice == 8: self.delete_order()
            elif choice == 9: self.display_table("waiterss")
            elif choice == 10: self.display_table("customers")
            elif choice == 11: self.display_table("menus")
            elif choice == 12: self.display_table("ordern")
            elif choice == 13:
                print("Exiting...")
                break
            else:
                print("Invalid option.")


if __name__ == "__main__":
    app = RestaurantDB()
    app.menu()
