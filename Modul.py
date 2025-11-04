def nothing(func):
    def nothing2(*args,**kwargs):
        print('Najot Ta`lim O`quvchisi')
        func(*args,**kwargs)
        print("Ekan")
    return nothing2
@nothing
def ism_familiya():
    print("Sarvar Abdurashidov")

ism_familiya()

# Decorator o`zi funksiya
# Bizga funksiyaga o`zgartirish kiritmasdan uni ishlashidan oldin va keyin qoshimcha funksiya bajarish yordamini beradigan funksiya
# ABSTRACT CLASS  bu bowqa classlar shabloni yani abstracc classni obyekti ham bomidi yani bu classdan
# Abstrakt metod — bu nomi bor, lekin ichida hech narsa yozilmagan metod.
# U faqat nimani qilish kerakligini aytadi, lekin qanday qilishini aytmaydi.

# employee order customers crud 2 ta sana qabul qiliw kk va ular orasidagi zakazlar chiqiwi kk