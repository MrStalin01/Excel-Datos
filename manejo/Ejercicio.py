"""Vas a crear un programa en Python que gestione archivos y carpetas para una supuesta aplicación de respaldo.
El programa debe hacer lo siguiente:

1. Comprobar si existe un directorio llamado Origen.
2. Si no existe, crearlo y generar dentro varios archivos de texto.
3. Leer el contenido de los archivos usando open().
Comprobar:
4. Si el nombre del archivo termina en .txt usando endswith()
5. Si una palabra clave (por ejemplo "backup") está contenida en el texto usando la cláusula in
6. Copiar archivos válidos a un directorio Respaldo usando shutil.copy
7. Copiar todo el directorio Respaldo a RespaldoTotal usando shutil.copytree
8. Cambia el nombre del archivo que contiene backup a importante.txt
9. Elimina los archivos no válidos con os.unlink"""
import shutil, os
os.chdir("C:\\Users\\Usuario\\Documents")
if not os.path.exists("C:\\Users\\Usuario\\Documents\\Origen"):
    os.mkdir("Origen")

os.chdir("Origen")
for i in range(10):
    open(f"archivo_{i}.txt","w")
    if i%2 == 0:
        open(f"archivo_{i}.md","w")

if not os.path.exists("Respaldo"):
    os.mkdir("../Respaldo")
listaFicheros = os.listdir("Origen")
for fichero in listaFicheros:
    if fichero.endswith(".txt"):
        shutil.copy(fichero, "../Respaldo")
        with open(fichero, "r") as f:
            contenido = f.read()
            if "backup" in contenido:
                shutil.copy(fichero, "../Respaldo")

os.chdir("C:\\Users\\Usuario\\Documents\\Origen")
shutil.copytree("Respaldo", "RespaldoTotal")
os.chdir("C:\\Users\\Usuario\\Documents\\Origen\\RespaldoTotal")
listaFicheros = os.listdir()
for fichero in listaFicheros:
    if not fichero.endswith(".txt"):
        with open(fichero, "r") as f:
            contenido = f.read()
            if "backup" in contenido:
                shutil.move(fichero, "importante.txt")

for fichero in listaFicheros:
    if not fichero.endswith(".txt"):
        os.unlink(fichero)