from personas import Cliente, Empleado
from pro import Bebida, Postre
from venta import Pedido, Inventario

def main():
    stock = Inventario()
    trabajador = Empleado(10, "alex", "alex@mail.com", "e01", "barista")

    trabajador.up_stock(stock, "cafe", 10)
    trabajador.up_stock(stock, "dona", 10)
    trabajador.up_stock(stock, "te", 10)

    print("sistema de cafeteria")
    nom_cli = input("nombre del cliente: ")
    cli = Cliente(1, nom_cli, "cliente@mail.com")

    while True:
        print(f"\nbienevenido {cli.nom}, atendido por {trabajador.nom}")
        print("1. cafe ($30)")
        print("2. dona ($15)")
        print("3. te ($20)")
        print("4. ver stock")
        print("5. salir")
        
        op = input("que va a llevar?: ")

        prod_elegido = None

        if op == "1":
            prod_elegido = Bebida(101, "cafe", 30.0, "grande", "caliente")
        elif op == "2":
            prod_elegido = Postre(201, "dona", 15.0, False, False)
        elif op == "3":
            prod_elegido = Bebida(102, "te", 20.0, "mediano", "caliente")
        elif op == "4":
            stock.aviso()
            continue
        elif op == "5":
            print("adiós")
            break
        else:
            print("opcion no valida")
            continue

        if prod_elegido:
            ticket = Pedido(500, [prod_elegido])
            if cli.comprar(ticket, stock):
                print("\nticket de compra")
                print(f"cliente: {cli.nom}")
                print(f"atendio: {trabajador.nom}")
                print(f"producto: {prod_elegido.nom}")
                print(f"total: ${ticket.calcular()}")

if __name__ == "__main__":
    main()