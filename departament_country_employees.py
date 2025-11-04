import psycopg2
from datetime import datetime

class DB:
    def __init__(self, dbname, user, password, host='localhost', port=5432):
        self.conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
        self.cur = self.conn.cursor()

    def execute(self, query, params=None):
        self.cur.execute(query, params)
        self.conn.commit()

    def fetchall(self):
        return self.cur.fetchall()

    def close(self):
        self.cur.close()
        self.conn.close()


class DepartamentManager:
    def __init__(self, db):
        self.db = db
        self.db.execute("""
            create table if not exists departament(
                id serial primary key,
                title varchar(100) not null
            )
        """)

    def add(self, title):
        self.db.execute("insert into departament(title) values(%s)", (title,))

    def show(self):
        self.db.execute("select * from departament order by id")
        rows = self.db.fetchall()
        for r in rows:
            print(r)

    def update(self, cid, new_title):
        self.db.execute("update departament set title=%s where id=%s", (new_title, cid))

    def delete(self, cid):
        self.db.execute("delete from departament where id=%s", (cid,))


class CountryManager:
    def __init__(self, db):
        self.db = db
        self.db.execute("""
            create table if not exists country(
                id serial primary key,
                title varchar(100),
                type varchar(50)
            )
        """)

    def add(self, title, type_):
        self.db.execute("insert into country(title, type) values(%s,%s)", (title, type_))

    def show(self):
        self.db.execute("select * from country order by id")
        rows = self.db.fetchall()
        for r in rows:
            print(r)

    def update(self, nid, new_title, new_type):
        self.db.execute("update country set title=%s, type=%s where id=%s",
                        (new_title, new_type, nid))

    def delete(self, nid):
        self.db.execute("delete from country where id=%s", (nid,))


class EmployeeManager:
    def __init__(self, db):
        self.db = db
        self.db.execute("""
            create table if not exists employees(
                id serial primary key,
                name varchar(50),
                last_name varchar(50),
                country varchar(50),
                departament varchar(50),
                salary varchar(25),
                email varchar(50),
                phone varchar(16)
            )
        """)

    def add(self, name, last_name, country, departament, salary, email, phone):
        self.db.execute(
            "insert into employees(name, last_name, country, departament, salary, email, phone) values(%s,%s,%s,%s,%s,%s,%s)",
            (name, last_name, country, departament, salary, email, phone)
        )

    def show(self):
        self.db.execute("select * from employees order by id")
        rows = self.db.fetchall()
        for r in rows:
            print(r)

    def update(self, nid, n_name, n_last_name, n_country, n_departament, n_salary, n_email, n_phone):
        self.db.execute(
            "update employees set name=%s, last_name=%s, country=%s, departament=%s, salary=%s, email=%s, phone=%s where id=%s",
            (n_name, n_last_name, n_country, n_departament, n_salary, n_email, n_phone, nid)
        )

    def delete(self, nid):
        self.db.execute("delete from employees where id=%s", (nid,))

    def view_with_configure_with2(self, departament_, country_):
        self.db.execute(
            "select * from employees where departament=%s and country=%s",
            (departament_, country_)
        )
        rows = self.db.fetchall()
        for r in rows:
            print(r)
    def view_with_configure_departament(self, departament_):
        self.db.execute(
            "select * from employees where departament=%s",
            (departament_,)
        )
        rows = self.db.fetchall()
        for r in rows:
            print(r)
    def view_with_configure_country(self,country_):
        self.db.execute(
            "select * from employees where country=%s",
            (country_,)
        )
        rows = self.db.fetchall()
        for r in rows:
            print(r)


db = DB("n71_baza", "n71_admin", "3103", "localhost", 5432)
departament = DepartamentManager(db)
country = CountryManager(db)
employees = EmployeeManager(db)


def departament_menu():
    while True:
        code = int(input(
            " [1] Add Department\n [2] View Departments\n [3] Update Department\n [4] Delete Department\n [5] Back\n >>> "
        ))
        if code == 1:
            t = input("Department title: ")
            departament.add(t)
        elif code == 2:
            departament.show()
        elif code == 3:
            departament.show()
            i = int(input("Enter department ID: "))
            nt = input("New title: ")
            departament.update(i, nt)
        elif code == 4:
            departament.show()
            i = int(input("Enter department ID to delete: "))
            departament.delete(i)
        elif code == 5:
            break
        else:
            print("Invalid choice!")


def country_menu():
    while True:
        code = int(input(
            " [1] Add Country\n [2] View Countries\n [3] Update Country\n [4] Delete Country\n [5] Back\n >>> "
        ))
        if code == 1:
            t = input("Country title: ")
            ct = input("Country type: ")
            country.add(t, ct)
        elif code == 2:
            country.show()
        elif code == 3:
            country.show()
            i = int(input("Enter country ID: "))
            nt = input("New title: ")
            nc = input("New type: ")
            country.update(i, nt, nc)
        elif code == 4:
            country.show()
            i = int(input("Enter country ID to delete: "))
            country.delete(i)
        elif code == 5:
            break
        else:
            print("Invalid choice!")


def employee_menu():
    while True:
        code = int(input(
            " [1] Add Employee\n [2] View Employees\n [3] Update Employee\n [4] Delete Employee\n [5] Filter by Department & Country\n [6] Back\n >>> "
        ))
        if code == 1:
            name = input("First name: ")
            last_name = input("Last name: ")
            country1 = input("Country: ")
            departament1 = input("Department: ")
            salary = input("Salary: ")
            email = input("Email: ")
            phone = input("Phone: ")
            employees.add(name, last_name, country1, departament1, salary, email, phone)
        elif code == 2:
            employees.show()
        elif code == 3:
            employees.show()
            i = int(input("Enter employee ID: "))
            nn = input("New first name: ")
            nln = input("New last name: ")
            nc = input("New country: ")
            nd = input("New department: ")
            ns = input("New salary: ")
            ne = input("New email: ")
            np = input("New phone: ")
            employees.update(i, nn, nln, nc, nd, ns, ne, np)
        elif code == 4:
            employees.show()
            i = int(input("Enter employee ID to delete: "))
            employees.delete(i)
        elif code == 5:
            code2 = int(input(" [1] ---> Configure with departament and country \n [2] ---> Configure with departament \n [3] ---> Configure with country \n >>> "))

            if code2 == 1 :
                depar = input("Filter by Department: ")
                count = input("Filter by Country: ")
                employees.view_with_configure_with2(depar, count)
            elif code2 == 2:
                depar = input("Filter by Department: ")
                employees.view_with_configure_departament(depar)
            elif code2 == 3:
                count = input("Filter by Country: ")
                employees.view_with_configure_country(count)

        elif code == 6:
            break
        else:
            print("Invalid choice!")


def main_menu():
    while True:
        code = int(input(
            " [1] Departments\n [2] Countries\n [3] Employees\n [4] Exit\n >>> "
        ))
        if code == 1:
            departament_menu()
        elif code == 2:
            country_menu()
        elif code == 3:
            employee_menu()
        elif code == 4:
            db.close()
            print("Program exited successfully.")
            break
        else:
            print("Invalid choice!")


main_menu()
