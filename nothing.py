# def nothing(func):
#     def nothing2(*args,**kwargs):
#         print('Najot Ta`lim O`quvchisi')
#         func(*args,**kwargs)
#         print("Ekan")
#     return nothing2
# @nothing
# def ism_familiya():
#     print("Sarvar Abdurashidov")
#
# ism_familiya()

# 1. Iterator va generator
# Pythonda iterator va generator malumotlarni ketma_ket olish uchun mo`ljallangan
# mexanizmlar bolib, ular katta hajmdagi malumotlarni
# samarali ishlatishga yordam beradi
#
# Iterator vaa Sequence Farqi:
# s = {2,6,1}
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


class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value


p = Person("VALI")
print(p.name)
p.name = 'ALI'
print(p.name)

# Bazada category news nomli jadval bor category ----> title bor    newsning -----> title , category_title , content, qowilgan va taxrirlangan vaqti
# bitta category ocirilsa undagi hamma news la ocib ketsn
