from datos import *
from funciones import *

def main():
    if not login(USUARIO, PASSWORD):
        return
    
    while True:
        print("""
        ##############################
        INSCRIPCIÓN DE CURSOS
        ##############################
        1.- Inscribir alumno
        2.- Resumen de inscripciones
        3.- Salir
        """)

        opcion = input("Ingrese una opcion: ")

        if opcion == "1":
            inscribir_alumno(cursos, inscripciones, alumnos)

        elif opcion == "2":
            mostrar_resumen(inscripciones, alumnos)
        
        elif opcion == "3":
            print("🙋🏽‍♂️ Programa finalizado")
            break
        
        else:
            print("❌ Opcion invalida")

if __name__=="__main__":
    main()