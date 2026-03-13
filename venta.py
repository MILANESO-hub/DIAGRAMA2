class Pedido:
    def __init__(self, idpe, lista):
        self.idpe = idpe
        self.lista = lista
        self.est = "pendiente"

    def calcular(self):
        res = 0
        for p in self.lista:
            if hasattr(p, 'total_b'):
                res += p.total_b()
            else:
                res += p.pre
        return res

    def checar(self, inv):
        for p in self.lista:
            nombre = p.nom.lower()
            if inv.items.get(nombre, 0) <= 0:
                print(f"no hay {nombre}")
                return False
        return True

class Inventario:
    def __init__(self):
        self.items = {}

    def bajar(self, nom, cant):
        if nom in self.items:
            self.items[nom] -= cant

    def aviso(self):
        print("reporte de stock")
        for k, v in self.items.items():
            if v < 3:
                print(f"queda poco de {k} ({v})")
            else:
                print(f"{k}: {v}")