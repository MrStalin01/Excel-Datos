import shutil, os
"""
os.chdir("C:\\Users\\Usuario\\Documents")
print(os.listdir())

Para copiar un archivo y enviarlo a otra parte -> shutil.copy("Ejemplo.txt", "C:\\Users\\Usuario\\Desktop\\sobrenombrenuevo.txt")


Fija un sitio -> chdir

Crea una carpeta -> os.mkdir()

Borra los ficheros -> os.unlink()

Borra los directorios vacios -> os.rmdir()

Borra la carpeta recursivamente -> shutil.rmtree()

shutil.move("nuevo.txt", "C:\\Users\\Usuario\\Desktop")

"""

#Ejercicio:
#-Fija un sitio chdir
#-Crea una carpeta os.mkdir()
#-Crea un file dentro con open()
#-Copiala en el escritorio con lo que tiene dentro

os.chdir("C:\\Users\\Usuario\\Documents")

os.mkdir("CarpetaCreada")
if not os.path.exists('CarpetaCreada/fichero.txt'):
    open("CarpetaCreada/fichero.txt","w")

shutil.copy("CarpetaCreada", "C:\\Users\\Usuario\\Desktop")

