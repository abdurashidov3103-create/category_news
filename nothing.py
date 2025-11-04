# 1.Iterator va generator
# Python'da iterator va generator ma'lumotlarni ketma-ket olish uchun mo'ljallangan
# mexanizmlar bo'lib, ular katta hajmdagi ma'lumotlarni
# samarali ishlatishga yordam beradi. Quyida ularning ta'rifi va
# ishlatilish maqsadi haqida tushuncha beriladi:
import time
from threading import Thread


# python da Sequence va Iterable ning farqi:
# s = {4,1,6}
# Iterable: Elementlar ketma-ket olinadigan har qanday obyekt
# (masalan, set, dict, yoki generator).
# Sequence: Tartiblangan va indeks orqali murojaat qilinadigan
# iterable (masalan, list, tuple, yoki str).
# print(s)  # → {1,4,6}

## Iterator nima?

# **Iteratorlar** - iterable ustidagi iteratsiyani boshqaradigan obyektlar.
# Iterator iterable dagi joriy elementni va keyingi elementni doim bilib turadi.

# Iterable dan iterator yaratish uchun uni iter() funksiyasiga solamiz:
# 1- m
# a = [1, 2, 4]
# a_iter = iter(a)
# print(a_iter)
# print(next(a_iter))
# print(next(a_iter))
# print(next(a_iter))
# print(next(a_iter))
#
# print(type(a_iter))
# print(type(a_iter))
# #
# s = 0
# try:
#     s += next(a_iter)
#     s += next(a_iter)
#     s += next(a_iter)
#     s += next(a_iter)
# except StopIteration:
#     print(s)
#     print("tugadi")
# print(next(a_iter))
# print(next(a_iter))
# print(next(a_iter))
# print(next(a_iter))
# print("salom1")
# for item in a_iter:
#     print(item)
# print("salom2")
# # 2- m
# d = [34,5,6,7,5]
# d_iter = iter(d)
# #
# while True:
#     try:
#         print(next(d_iter))
#     except StopIteration:
#         break

# 2.Fayl obyekti iteratormi?
# f = open('baza_and_python.py')
# print(next(f))
# print(next(f))

# Iteratorni OOP da qurish:
# class Counter:
#     def __init__(self, low, high):
#         self.current = low - 1
#         self.high = high
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.current += 1
#
#         if self.current < self.high:
#             return self.current
#         raise StopIteration
# class Counter:
#     def __init__(self, start, stop):
#         self.start = start + 1
#         self.stop = stop
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.start -= 1
#
#         if self.start > self.stop:
#             return self.start
#         raise StopIteration
# #
# #
# # #
# # #
# #
# for elem in Counter(10, -10):
#     print(elem)
# print(type(Counter(1, 10)))


# Generator -iterator qaytaruvchi funksiya bo’lib, iterator
# yaratishning oson yo’li hisoblanadi.
# 1-m
# def try_generator(y):
#     n = y
#     n += 1
#     print("bajarildi")
#     yield n
#
#     n *= 2
#     print("bajarildi 2")
#     yield n
#
#     n += 10
#     print("bajarildi 3")
#     yield n
# # #
# # # #
# result = try_generator(3)
# print(type(result))
# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))
# print(result)
# #
# for item in result:
#     print(item)
# #
def generator_manager(n):

    for i in range(1,n+1):
        yield i*i
#
#
#
#
# for i in generator_manager(10):
#     print(i)
# generator va for sikli:
# def for_gen(start, stop):
#     for i in range(start, stop):
#         yield i
# # #
# result = for_gen(1, 5)
# # #
# print(result)
# #
# for item in result:
#     print(item)
# def gen_for(a, b):
#     s = 0
#     for i in range(a, b, -1):
#         s += i
#         yield s
# r = gen_for(10,5)
# for item in r:
#     print(item)
# # Anonim generator yaratish
# my_list_com =  [num for num in range(1000)]
# print(my_list_com)

my_generator = (num for num in range(10))
# print(my_generator)
# for i in my_generator:
#     print(i)

# class Counter:
#     def __init__(self, start, stop):
#         self.start = start - 1
#         self.stop = stop
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.start += 1
#         if self.start < self.stop:
#             return self.start
#         raise StopIteration
#
#
# a = Counter(1, 10)
# for item in a:
#     print(item)

# a = (i for i in range(1, 100) if i % 5 == 0 and i % 2 == 1)
# # print(a)
# for i in a:
#     print(i, end=" ")

# barcha s i ga teng lekn barcha i s ga teng emas


# def sanoq(y):
#     for i in range(1,11):
#         yield i
# result = sanoq(10)
# for i in sanoq(10):
#    print(next(result))

# n = int(input('son kiriting: '))
# my_gen = (i * i for i in range(n) if i % 2 != 0)
# a = my_gen
# for i in range(n):
#     print(next(a))


# class Person:
#     def __init__(self, name):
#         self._name = name
#
#     @property
#     def name(self):
#         return self._name
#
#     @name.setter
#     def name(self, value):
#         self._name = value
#
#
# p = Person("VALI")
# print(p.name)
# p.name = 'ALI'
# print(p.name)

# Bazada category news nomli jadval bor category ----> title bor    newsning -----> title , category_title , content, qowilgan va taxrirlangan vaqti
# bitta category ocirilsa undagi hamma news la ocib ketsn


# def generator_1(y):
#     n = y
#     yield n*n
#
#     n = y
#     n += 1
#     yield n*n
#
#     n = y
#     n += 2
#     yield n*n
# result = generator_1(5)
# print(next(result))
# print(next(result))
# print(next(result))

# class generator1:
#     def __init__(self, start, stop):
#         self.start = start
#         self.stop = stop
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.start += 1
#         if self.start < self.stop:
#             return self.start
#         raise StopIteration
#
#
# for i in generator1(start=0, stop=11):
#     print(i)



# import sqlite3
#
# conn = sqlite3.connect("database.db")  # Agar fayl bo‘lmasa, avtomatik yaratiladi
# cur = conn.cursor()  # Kursor obyektini yaratamiz
#
# s1 = """
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER
#     )
# """
# s12="""
# insert into users(name,age)
# values ('ali1',21),('ali2',12);
# """
#
# s2="SELECT * FROM users"
# conn.commit()  # O‘zgarishlarni saqlash
#
# # cur.execute(s1)
# cur.executescript(s12)# malumot Qo'shish
# print("bajarildi")
# # rows = cur.fetchall()  # Natijalarni olish
# # print(rows)
# # for row in rows:
#
#     # print(row)  # Har bir qatorni chiqarish
# cur.close()
# conn.close()


# static

# a = [1,2,3,4,5,6,7,8,9]
#
# class SUM:
#     @staticmethod
#     def sum(a:list):
#         return sum(a)
# print(SUM.sum(a))

# class

# class A:
#     def __init__(self,son):
#         self.son = son
#     @classmethod
#     def qoshish(cls):
#         cls.qoshish()

# departament nomli jadval bor departamentning title,id not null country degan jadval bor title , type employee degan jadval name ,last_name,country,departament,salary,email,phone
# 3 ta jadval ucun crud employeelarda 2 ta kiritiw boladi qatli iwchi va qattagi iwci


# def io_b(sec):
#     print(f"bowlandi")
#     time.sleep(sec,)
#     print("tugadi")
#
# p1 = Thread(target = io_b,args = (8,))
# p2 = Thread(target= io_b,args = (9,))
# p1.start()
# p2.start()
# p1.join()
# p2.join()

import asyncio

async def f1():
    print("f1 bowlandi")
    await asyncio.sleep(3)
    print("f1 tugadi")
async def f2():
    print("f2 bowlandi")
    await asyncio.sleep(3)
    print("f2 tugadi")
async def f3():
    await asyncio.gather(f1(),f2())
asyncio.run(f3())
