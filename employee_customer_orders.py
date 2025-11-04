import psycopg2
from datetime import date, datetime

class database:
    def __init__(self, dbname, user, password, host='localhost', port=5432):
        self.conn = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port
        )
        self.cur = self.conn.cursor()

    def execute(self, query, params=None):
        self.cur.execute(query, params)
        self.conn.commit()

    def fetchall(self):
        return self.cur.fetchall()

    def close(self):
        self.cur.close()
        self.conn.close()


class employee:
    def __init__(self, db: database):
        self.db = db

    def create(self, name, position, salary):
        query = """insert into employees (name, position, salary)
                   values (%s, %s, %s)"""
        self.db.execute(query, (name, position, salary))
        print("employee qo'shildi!")

    def read_all(self):
        self.db.execute("select * from employees")
        data = self.db.fetchall()
        for row in data:
            print(row)

    def update(self, emp_id, name=None, position=None, salary=None):
        query = """update employees set 
                   name = coalesce(%s, name),
                   position = coalesce(%s, position),
                   salary = coalesce(%s, salary)
                   where id = %s"""
        self.db.execute(query, (name, position, salary, emp_id))
        print("employee yangilandi!")

    def delete(self, emp_id):
        self.db.execute("delete from employees where id = %s", (emp_id,))
        print("employee o'chirildi!")


class customer:
    def __init__(self, db: database):
        self.db = db

    def create(self, name, phone, email):
        query = """insert into customers (name, phone, email)
                   values (%s, %s, %s)"""
        self.db.execute(query, (name, phone, email))
        print("customer qo'shildi!")

    def read_all(self):
        self.db.execute("select * from customers")
        data = self.db.fetchall()
        for row in data:
            print(row)

    def update(self, customer_id, name=None, phone=None, email=None):
        query = """update customers set 
                   name = coalesce(%s, name),
                   phone = coalesce(%s, phone),
                   email = coalesce(%s, email)
                   where id = %s"""
        self.db.execute(query, (name, phone, email, customer_id))
        print("customer yangilandi!")

    def delete(self, customer_id):
        self.db.execute("delete from customers where id = %s", (customer_id,))
        print("customer o'chirildi!")


class order:
    def __init__(self, db: database):
        self.db = db

    def create(self, customer_id, employee_id, order_date, amount):
        query = """insert into orders (customer_id, employee_id, order_date, amount)
                   values (%s, %s, %s, %s)"""
        self.db.execute(query, (customer_id, employee_id, order_date, amount))
        print("order qo'shildi!")

    def read_all(self):
        self.db.execute("""
            select o.id, c.name as customer, e.name as employee, o.order_date, o.amount
            from orders o
            join customers c on o.customer_id = c.id
            join employees e on o.employee_id = e.id
        """)
        data = self.db.fetchall()
        for row in data:
            print(row)

    def update(self, order_id, amount=None):
        query = """update orders set amount = coalesce(%s, amount)
                   where id = %s"""
        self.db.execute(query, (amount, order_id))
        print("order yangilandi!")

    def delete(self, order_id):
        self.db.execute("delete from orders where id = %s", (order_id,))
        print("order o'chirildi!")


def view_with_configure(db: database, start_date, end_date):
    query = """
        select o.id, c.name as customer, e.name as employee, o.order_date, o.amount
        from orders o
        join customers c on o.customer_id = c.id
        join employees e on o.employee_id = e.id
        where o.order_date between %s and %s
        order by o.order_date;
    """
    db.execute(query, (start_date, end_date))
    results = db.fetchall()
    print(f"\nzakazlar {start_date} dan {end_date} gacha:\n")
    for row in results:
        print(f"id: {row[0]}, customer: {row[1]}, employee: {row[2]}, sana: {row[3]}, summa: {row[4]}")


def manager():
    db = database(dbname="n71_baza", user="n71_admin", password="3103")
    emp = employee(db)
    cust = customer(db)
    ordr = order(db)

    while True:
        print("\n--- manager menyusi ---")
        print("1. employee crud")
        print("2. customer crud")
        print("3. order crud")
        print("4. view_with_configure (sanalar oralig'i)")
        print("0. chiqish")

        choice = input("tanlang: ")

        if choice == "1":
            print("\n1. create\n2. read\n3. update\n4. delete")
            ch = input("amalni tanlang: ")
            if ch == "1":
                n = input("ism: ")
                p = input("lavozim: ")
                s = float(input("maosh: "))
                emp.create(n, p, s)
            elif ch == "2":
                emp.read_all()
            elif ch == "3":
                i = int(input("id: "))
                n = input("yangi ism (bo'sh qoldirish mumkin): ") or None
                p = input("yangi lavozim (bo'sh qoldirish mumkin): ") or None
                s = input("yangi maosh (bo'sh qoldirish mumkin): ")
                s = float(s) if s else None
                emp.update(i, n, p, s)
            elif ch == "4":
                i = int(input("id: "))
                emp.delete(i)

        elif choice == "2":
            print("\n1. create\n2. read\n3. update\n4. delete")
            ch = input("amalni tanlang: ")
            if ch == "1":
                n = input("ism: ")
                ph = input("telefon: ")
                em = input("email: ")
                cust.create(n, ph, em)
            elif ch == "2":
                cust.read_all()
            elif ch == "3":
                i = int(input("id: "))
                n = input("yangi ism: ") or None
                ph = input("yangi telefon: ") or None
                em = input("yangi email: ") or None
                cust.update(i, n, ph, em)
            elif ch == "4":
                i = int(input("id: "))
                cust.delete(i)

        elif choice == "3":
            print("\n1. create\n2. read\n3. update\n4. delete")
            ch = input("amalni tanlang: ")
            if ch == "1":
                cid = int(input("customer id: "))
                eid = int(input("employee id: "))
                sana = input("buyurtma sanasi (YYYY-MM-DD): ")
                amt = float(input("miqdor: "))
                ordr.create(cid, eid, sana, amt)
            elif ch == "2":
                ordr.read_all()
            elif ch == "3":
                oid = int(input("order id: "))
                amt = float(input("yangi miqdor: "))
                ordr.update(oid, amt)
            elif ch == "4":
                oid = int(input("order id: "))
                ordr.delete(oid)

        elif choice == "4":
            start = input("boshlanish sanasi (YYYY-MM-DD): ")
            end = input("tugash sanasi (YYYY-MM-DD): ")
            view_with_configure(db, start, end)

        elif choice == "0":
            print("chiqildi!")
            db.close()
            break

        else:
            print("xato tanlov!")


if __name__ == "__main__":
    manager()
