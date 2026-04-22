# 9-m
class Dars:
    def boshlash(self):
        print("Dars boshlandi")
    def tushuntirish(self):
        self.boshlash()
        print("Mavzu tushuntirildi")
    def yakunlash(self):
        self.tushuntirish()
        print("Dars tugadi")

d1 = Dars()
d1.boshlash()
print("---------")
d1.tushuntirish()
print("---------")
d1.yakunlash()
