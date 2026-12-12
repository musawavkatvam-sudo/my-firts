class Odam:
    def init(self, ism, yosh, shahar, davlat):
        self.ism = ism
        self.yosh = yosh
        self.shahar = shahar
        self.davlat = davlat

p1 = Odam("Linus", 30, "Toshkent", "O'zbekiston")

print(p1.ism)
print(p1.yosh)
print(p1.shahar)
print(p1.davlat)

class Odam:
    def init(self, ism, yosh, shahar, davlat):
        self.ism = ism
        self.yosh = yosh
        self.shahar = shahar
        self.davlat = davlat

    def tanishtir(self):
        print(self.ism + " " + str(self.yosh) + " yoshda, " + self.shahar + "dan")

p1 = Odam("Linus", 30, "Toshkent", "O'zbekiston")
p1.tanishtir()


class Odam:
    def init(self, ism, yosh=18):
        self.ism = ism
        self.yosh = yosh

    def salomlash(self):
        print("Salom, men " + self.ism)

p1 = Odam("Ali", 20)
p1.salomlash()
print(p1.yosh)


class It:
    def init(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def hurish(self):
        print(self.ism + " says Woof!")

d1 = It("Buddy", 3)
d1.hurish()
