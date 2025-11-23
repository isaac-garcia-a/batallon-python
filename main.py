from batallon.escuadra import Escuadra
from batallon.soldado import Soldado
from batallon.enums import RangoSoldado, TipoEscuadra

def mostrar_menu(escuadra):
    print("\n" + "="*30)
    print(f"     ESCUADRA {escuadra.nombre.upper()} (#{escuadra.numero})")
    print("="*30)
    print("1. Agregar soldado")
    print("2. Listar soldados")
    print("3. Remover soldado")
    print("4. Mostrar soldados aptos")
    print("5. Cambiar edad mínima")
    print("6. Salir")

def seleccionar_rango():
    print("\nSeleccione el rango:")
    for i, rango in enumerate(RangoSoldado, start=1):
        print(f"{i}. {rango.name}")
    idx = int(input("Rango: "))
    return list(RangoSoldado)[idx - 1]

def main():
    esc = Escuadra("Alpha", 1, TipoEscuadra.INFANTERIA)
    print(f"\nEscuadra creada: {esc}")

    while True:
        mostrar_menu(esc)
        op = input("> ")

        if op == "1":
            nombre = input("Nombre: ")
            edad = int(input("Edad: "))
            rango = seleccionar_rango()

            soldado = Soldado(nombre, edad, rango, "APTO")
            ok, msg = esc.agregarSoldado(soldado)
            print(msg)

        elif op == "2":
            print("\n--- LISTA DE SOLDADOS ---")
            for s in esc.soldados:
                print(s.descripcion())
            if not esc.soldados:
                print("No hay soldados registrados.")

        elif op == "3":
            nombre = input("Nombre del soldado a remover: ")
            ok = esc.removerSoldadoPorNombre(nombre)
            print("Removido." if ok else "No encontrado.")

        elif op == "4":
            print("\n--- SOLDADOS APTOS ---")
            aptos = esc.obtenerSoldadosAptos()
            for s in aptos:
                print(s.descripcion())
            if not aptos:
                print("No hay soldados aptos.")

        elif op == "5":
            nueva = int(input("Nueva edad mínima: "))
            Soldado.cambiarEdadMinimaServicio(nueva)
            print(f"Edad mínima cambiada a {nueva}.")

        elif op == "6":
            print("Saliendo...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
