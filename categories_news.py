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


class CategoryManager:
    def __init__(self, db):
        self.db = db
        self.db.execute("""
            create table if not exists categories(
                id serial primary key,
                title varchar(100) not null,
                created_at timestamp default now(),
                updated_at timestamp default now()
            )
        """)

    def add(self, title):
        self.db.execute("insert into categories(title) values(%s)", (title,))

    def show(self):
        self.db.execute("select * from categories order by id")
        rows = self.db.fetchall()
        for r in rows:
            print(r)

    def update(self, cid, new_title):
        self.db.execute("update categories set title=%s, updated_at=%s where id=%s",
                        (new_title, datetime.now(), cid))

    def delete(self, cid):
        self.db.execute("delete from news where category_id=%s", (cid,))
        self.db.execute("delete from categories where id=%s", (cid,))


class NewsManager:
    def __init__(self, db):
        self.db = db
        self.db.execute("""
            create table if not exists news(
                id serial primary key,
                title varchar(100),
                content text,
                category_id int references categories(id) on delete cascade,
                created_at timestamp default now(),
                updated_at timestamp default now()
            )
        """)

    def add(self, title, content, category_id):
        self.db.execute("insert into news(title, content, category_id) values(%s,%s,%s)",
                        (title, content, category_id))

    def show(self):
        self.db.execute("""
            select n.id, n.title, c.title as category, n.content, n.created_at, n.updated_at
            from news n join categories c on n.category_id=c.id order by n.id
        """)
        rows = self.db.fetchall()
        for r in rows:
            print(r)

    def update(self, nid, new_title, new_content):
        self.db.execute("update news set title=%s, content=%s, updated_at=%s where id=%s",
                        (new_title, new_content, datetime.now(), nid))

    def delete(self, nid):
        self.db.execute("delete from news where id=%s", (nid,))


db = DB("n71_baza", "n71_admin", "3103", "localhost", 5432)
cat = CategoryManager(db)
news = NewsManager(db)



def category_menu():
    while True:
        print("\n1. add category")
        print("2. show categories")
        print("3. update category")
        print("4. delete category")
        print("5. back")
        c = input(">>> ")
        if c == "1":
            t = input("title: ")
            cat.add(t)
        elif c == "2":
            cat.show()
        elif c == "3":
            i = int(input("id: "))
            nt = input("new title: ")
            cat.update(i, nt)
        elif c == "4":
            i = int(input("id: "))
            cat.delete(i)
        elif c == "5":
            main_menu()

def news_menu():
    while True:
        print("\n1. add news")
        print("2. show news")
        print("3. update news")
        print("4. delete news")
        print("5. back")
        c = input(">>> ")
        if c == "1":
            t = input("title: ")
            ct = input("content: ")
            cid = int(input("category id: "))
            news.add(t, ct, cid)
        elif c == "2":
            news.show()
        elif c == "3":
            i = int(input("id: "))
            nt = input("new title: ")
            nc = input("new content: ")
            news.update(i, nt, nc)
        elif c == "4":
            i = int(input("id: "))
            news.delete(i)
        elif c == "5":
            main_menu()


def main_menu():
    print("\n1. categories")
    print("2. news")
    print("3. exit")
    while True:
        c = input(">>> ")
        if c == "1":
            category_menu()
        elif c == "2":
            news_menu()
        elif c == "3":
            db.close()
            break
main_menu()