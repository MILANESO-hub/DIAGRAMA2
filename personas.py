from abc import ABC, abstractmethod

class Persona(ABC):
    def __init__(self, idp, nom, mail):
        self.idp = idp
        self.nom = nom
        self.mail = mail

class Cliente(Persona):
    def __init__(self, idp, nom, mail):
        super().__init__(idp, nom, mail)
        self.pts = 0
        self.peds = []

    def comprar(self, ped, inv):
        if ped.checar(inv):
            for p in ped.lista:
                inv.bajar(p.nom.lower(), 1)
            self.peds.append(ped)
            self.pts += 10
            print(f"venta lista. puntos: {self.pts}")
            return True
        else:
            print("no se pudo completar")
            return False

class Empleado(Persona):
    def __init__(self, idp, nom, mail, ide, rol):
        super().__init__(idp, nom, mail)
        self.ide = ide
        self.rol = rol

    def up_stock(self, inv, item, cant):
        inv.items[item] = inv.items.get(item, 0) + cant
        print(f"stock de {item} ahora es {inv.items[item]}")