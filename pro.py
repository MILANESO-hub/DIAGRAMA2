class ProductoBase:
    def __init__(self, idpr, nom, pre):
        self.idpr = idpr
        self.nom = nom
        self.pre = pre

class Bebida(ProductoBase):
    def __init__(self, idpr, nom, pre, tam, temp):
        super().__init__(idpr, nom, pre)
        self.tam = tam
        self.temp = temp
        self.mods = []

    def mas_extra(self, mod):
        self.mods.append(mod)

    def total_b(self):
        return self.pre + (len(self.mods) * 2.5)

class Postre(ProductoBase):
    def __init__(self, idpr, nom, pre, veg, glu):
        super().__init__(idpr, nom, pre)
        self.veg = veg
        self.glu = glu