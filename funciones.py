def login(usuario_correcto, constrasena_correcta):
    intentos = 0
    max_intentos = 3

    while intentos < max_intentos:
        usuario = input("Usuario: ")
        contrasena = input("Contraseña: ")

        if usuario == usuario_correcto and contrasena == constrasena_correcta:
            print("\n✅ Acceso concedido.\n")
            return True
     
        intentos += 1
        print(f"❌ Usuario o contraseña incorrectos. Intento {intentos} de {max_intentos}")

    print("\n⛔ Se alcanzó el máximo de intentos. Programa finalizado.")
    return False


def mostar_cursos(cursos):
    for codigo, curso in cursos.items():
        nombre, cupos = curso
        print(f"{codigo}.- {nombre} | Cupos: {cupos}")

def inscribir_alumno(cursos, inscripciones, alumnos):
    mostar_cursos(cursos)

    asignatura = input("Seleccione un curso (0 para salir): ")
    if asignatura == 0:
        return
    
    if not asignatura.isdigit():
        print("❌ Debe ingresar solamente numeros")
        return
    
    asignatura = int(asignatura)

    if asignatura not in cursos:
        print("❌ Curso no encontrado")
        return
    
    nombre_curso, cupos = cursos[asignatura]

    if cupos == 0:
        print("❌ No quedan cupos")
        return
    
    nombre = input("Ingrese el nombre del alumnos: ").capitalize()
    inscripciones.append((nombre, nombre_curso))
    alumnos.add(nombre)

    cursos[asignatura] = (nombre_curso, cupos -1)

    print(f"✅ {nombre} inscirto correctamente en {nombre_curso}")

def mostrar_resumen(inscripciones, alumnos):
    
    if len(inscripciones) == 0:
        print("No existen inscripciones")
        return
    
    print(f"Cantidad de inscripciones: {len(inscripciones)}")
    for alumno, curso in inscripciones:
        print(f"👤{alumno} - 💻{curso}")

    print(f"Cantidad de alumnos registrados: {len(alumnos)}")
    for alumno in alumnos:
        print(f"👤{alumno}")