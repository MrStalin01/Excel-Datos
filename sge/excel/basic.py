import hoja
import openpyxl as ox

# workbook -> conjunto de hojas
# sheet -> hoja de calculo
# columnas (A,B,C...) y filas (1,2,3...)
# cell -> cuadrado de la tabla
# HojaEnUso = workbook.active -> Te da la hoja on top, en activo

"""
print(notas_sheet["A2"].value)
alumno = notas_sheet["A3"]

if alumno.value == "Jesu":
    print("Yes")
    print(alumno.coordinate)

custom_sheet = workbook["Notas"]
print(custom_sheet)
cel = custom_sheet.cell(row=1, column=3)
print(cel.value)"""

workbook = ox.load_workbook("Ejemplo.xlsx")
print(type(workbook))
hojas = workbook.sheetnames
notas_sheet= workbook["Notas"]
print(notas_sheet)

print(f"Filas: {notas_sheet.min_row}")
print(f"Filas: {notas_sheet.max_row}")
print(f"Columnas: {notas_sheet.min_column}")
print(f"Columnas: {notas_sheet.max_column}")

# Calcular y mostrar las medias de los alumnos con su nombre
# Los ejercicios cuentan un 50% y el examen otro 50%

"""for fila in range(2, notas_sheet.max_row + 1):
    sum_examen = 0
    for columna in range(2, notas_sheet.max_column):
        sum_examen += hojas.cell(fila, columna).value
    media = sum_examen // (hoja.max_column -1 * 0.5)"""




