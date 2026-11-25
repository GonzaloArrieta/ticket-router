import csv
from pathlib import Path
from clasificador import clasificar

RUTA = Path(__file__).parent.parent / "evals" / "tickets.csv"

def cargar_casos():
    with open(RUTA, encoding="utf-8") as f:
        return list(csv.DictReader(f))

if __name__ == "__main__":
    casos = cargar_casos()
    aciertos = 0
    fallos = []

    for caso in casos:
        resultado = clasificar(caso["ticket"])
        if resultado["categoria"] == caso["categoria_esperada"]:
            aciertos += 1
        else:
            fallos.append((caso, resultado))

    print(f"\n{aciertos}/{len(casos)}\n")

    for caso, resultado in fallos:
        print(f"[{caso['id']}] {caso['ticket']}")
        print(f"  esperaba: {caso['categoria_esperada']}")
        print(f"  dijo:     {resultado['categoria']} ({resultado['confianza']})")
        print(f"  razon:    {resultado['razon']}\n")