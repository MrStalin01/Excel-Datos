import openpyxl

workbook = openpyxl.load_workbook("Segundo.xlsx")
Hoja = workbook["Population by Census Tract"]
estados = set()

for fila in range(2, Hoja.max_row + 1):
    estado = Hoja["B" + str(fila)].value
    if estado is not None:
        estados.add(estado)

print(f"Numero de estados: {len(estados)} ")
