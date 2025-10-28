import psycopg2
from datetime import datetime
class ContactManager:
    def __init__(self, dbname, user, password, host='localhost', port=5432):
        self.connection = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port
        )
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100),
            phone VARCHAR(20),
            email VARCHAR(100)
        )
        """)
        self.connection.commit()

    def add_contact(self, name, phone, email):
        query = "INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)"
        self.cursor.execute(query, (name, phone, email))
        self.connection.commit()
        print("Kontakt muvaffaqiyatli qo‘shildi!")

    def delete_contact(self, contact_id):
        query = "DELETE FROM contacts WHERE id = %s"
        self.cursor.execute(query, (contact_id,))
        self.connection.commit()
        print("🗑Kontakt o‘chirildi!")

    def get_contacts(self):
        self.cursor.execute("SELECT * FROM contacts ORDER BY id")
        rows = self.cursor.fetchall()
        if not rows:
            print("Kontaktlar mavjud emas.")
        else:
            for r in rows:
                print(f"ID: {r[0]} | Name: {r[1]} | Phone: {r[2]} | Email: {r[3]}")

    def close(self):
        self.cursor.close()
        self.connection.close()


class sms_manager:
    def __init__(self, dbname, user, password, host='localhost', port=5432):
        self.connection = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port
        )
        self.cursor = self.connection.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
        create table if not exists messages (
            id serial primary key,
            recipient varchar(100),
            message text,
            sent_time timestamp default current_timestamp
        )
        """)
        self.connection.commit()

    def send_message(self, recipient, message):
        query = "insert into messages (recipient, message, sent_time) values (%s, %s, %s)"
        self.cursor.execute(query, (recipient, message, datetime.now()))
        self.connection.commit()
        print("xabar yuborildi")

    def delete_message(self, message_id):
        query = "delete from messages where id = %s"
        self.cursor.execute(query, (message_id,))
        self.connection.commit()
        print("xabar o'chirildi")

    def view_messages(self):
        self.cursor.execute("select * from messages order by sent_time desc")
        rows = self.cursor.fetchall()
        if not rows:
            print("xabarlar mavjud emas")
        else:
            print("\n--- xabarlar ro'yxati ---")
            for r in rows:
                print(f"id: {r[0]} | kimga: {r[1]} | xabar: {r[2]} | vaqt: {r[3]}")

    def close(self):
        self.cursor.close()
        self.connection.close()


def run_sms_manager():
    manager2 = sms_manager('n71_baza', 'n71_admin', '3103')
    while True:
        choice = int(input("[1] ---> xabar yuborish \n [2] ---> xabarlarni ko'rish \n [3] ---> xabarni o'chirish \n [4] ---> Orqaga \n [5] ---> Chiqish \n >>>"))
        if choice == 1:
            recipient = input("kimga: ")
            message = input("xabar matni: ")
            manager2.send_message(recipient, message)
        elif choice == 2:
            manager2.view_messages()
        elif choice == 3:
            manager2.view_messages()
            message_id = input("o'chiriladigan xabar id: ")
            manager2.delete_message(message_id)
        elif choice == 5:
            manager2.close()
            print("dastur yakunlandi")
            break
        elif choice == 4:
            manager()
        else:
            print("noto'g'ri tanlov")


def run_contact_manager():
    manager1 = ContactManager('n71_baza', 'n71_admin', '3103')
    while True:
        choice = int(input("[1] ---> Kontakt qo'shish \n [2] ---> Kontaktlarni ko‘rish \n [3] ---> Kontaktni o‘chirish \n [4] ---> Orqaga \n [5] ---> Chiqish \n >>>"))
        if choice == 1:
            name = input("Ism: ")
            phone = input("Telefon: ")
            email = input("Email: ")
            manager1.add_contact(name, phone, email)
        elif choice == 2:
            manager1.get_contacts()
        elif choice == 3:
            manager1.get_contacts()
            contact_id = input("O‘chiriladigan kontakt ID: ")
            manager1.delete_contact(contact_id)
        elif choice == 4:
            manager()
        elif choice == 5:
            manager1.close()
            print("Dastur yakunlandi.")
            break
        else:
            print("Noto‘g‘ri tanlov!")

def manager():
    while True:
       code = int(input(" [1] ---> Sms Manager \n [2] ---> Contact Manager \n [3] ---> Chiqish \n >>>"))
       if code == 1:
        run_sms_manager()
       elif code == 2:
        run_contact_manager()
       else:
        print("Notogri tanlov")

manager()
