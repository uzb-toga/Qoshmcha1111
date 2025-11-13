class Kvadrat:
    @staticmethod
    def maydon(tomon):
        return tomon ** 2

a = 5
print(f"Tomoni {a} bo'lgan kvadratning maydoni: {Kvadrat.maydon(a)}")

#ikkinchi
class Hay:
    @classmethod
    def no (cls,Ming):
        return f'Hay soni: {Ming}ta'
s=int(input("Hay son kriting:"))
print(Hay.on(s))
#uchinchi
class Yoq:
    @staticmethod
    def Hay(s):
        return f'Farqi{s}'
    print(Hay( "Atiribut krish yoq "))
class Hop:
    @classmethod
    def farqi(cls,d):
        return f'Farq:{d}'
    print(Yoq.farqi("Clas attiri butiga kirish bor"))

#tortinchi
class Men:
    def __init__(self, isim, yosh):
        self.isim = isim
        self.yosh = yosh

    @classmethod
    def hay(cls, isim, yosh):
        return cls(isim, yosh)


obj = Men.hay("Jasur", 17)
print(obj.isim, obj.yosh)
#beshinchi
class Matematika:
    @staticmethod
    def kopaytma(a, b):
        return a * b

natija = Matematika.kopaytma(5, 7)
print(f"5 × 7 = {natija}")



