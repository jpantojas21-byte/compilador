import re
import time
import sys

# Expresiones regulares para validar
REGEX_ESTUDIANTE = r"^202[0-9]-[0-9]{5}$"   # Formato: 202X-12345
REGEX_CURSO = r"^[A-Z]{3}[0-9]{3}$"         # Formato: ABC123

def validar_instruccion(linea):
    errores = []  # lista de errores
    linea_limpia = linea.strip()

    # Validar punto y coma
    if not linea_limpia.endswith(";"):
        errores.append("Falta ';' al final")
        linea_limpia = linea_limpia  # no quitamos nada
    else:
        linea_limpia = linea_limpia[:-1]  # quitar el ';' para analizar tokens

    tokens = linea_limpia.split()

    # Validar que al menos haya instrucción y entidad
    if len(tokens) < 2:
        errores.append("Instrucción incompleta")
        return False, "; ".join(errores)

    # ----------------------------
    # INSERT
    # ----------------------------
    if tokens[0] == "INSERT":
        if tokens[1] == "estudiante":
            if len(tokens) != 4:
                errores.append("Formato inválido en INSERT estudiante (se espera: INSERT estudiante <nombre> <código>)")
            else:
                nombre, codigo = tokens[2], tokens[3]
                if not nombre.isalpha():
                    errores.append(f"Nombre inválido ({nombre})")
                if not re.match(REGEX_ESTUDIANTE, codigo):
                    errores.append(f"código de estudiante inválido ({codigo})")

        elif tokens[1] == "curso":
            if len(tokens) != 4:
                errores.append("Formato inválido en INSERT curso (se espera: INSERT curso <nombre> <código>)")
            else:
                nombre, codigo = tokens[2], tokens[3]
                if not nombre.isalpha():
                    errores.append(f"Nombre de curso inválido ({nombre})")
                if not re.match(REGEX_CURSO, codigo):
                    errores.append(f"código de curso inválido ({codigo})")

        else:
            errores.append(f"Entidad desconocida ({tokens[1]})")

    # ----------------------------
    # SHOW
    # ----------------------------
    elif tokens[0] == "SHOW":
        if tokens[1] == "estudiante":
            if len(tokens) != 3:
                errores.append("Formato inválido en SHOW estudiante (se espera: SHOW estudiante <nombre>)")
            else:
                nombre = tokens[2]
                if not nombre.isalpha():
                    errores.append(f"Nombre inválido ({nombre})")

        elif tokens[1] == "curso":
            if len(tokens) != 3:
                errores.append("Formato inválido en SHOW curso (se espera: SHOW curso <código>)")
            else:
                codigo = tokens[2]
                if not re.match(REGEX_CURSO, codigo):
                    errores.append(f"código de curso inválido ({codigo})")

        else:
            errores.append(f"Entidad desconocida ({tokens[1]})")

    # ----------------------------
    # Instrucción desconocida
    # ----------------------------
    else:
        errores.append(f"Instrucción desconocida ({tokens[0]})")

    if errores:
        return False, "; ".join(errores)
    return True, "ejecutada"


def mostrar_barra(progreso, total, ancho=30):
    """Muestra una barra de progreso en la consola."""
    porcentaje = progreso / total
    completado = int(ancho * porcentaje)
    barra = "█" * completado + "-" * (ancho - completado)
    sys.stdout.write(f"\r[{barra}] {progreso}/{total}")
    sys.stdout.flush()


def procesar_archivo(nombre_archivo):
    """Lee y procesa cada instrucción del archivo."""
    with open(nombre_archivo, "r") as f:
        lineas = f.readlines()

    total = len([l for l in lineas if l.strip() and not l.strip().startswith("#")])
    procesadas = 0
    exitos = 0
    errores = 0

    print("\nProcesando instrucciones...\n")
    for linea in lineas:
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue

        procesadas += 1
        valido, mensaje = validar_instruccion(linea)
        time.sleep(0.2)  # Simula tiempo de procesamiento

        if valido:
            print(f"\nInstrucción válida: {mensaje}")
            exitos += 1
        else:
            print(f"\nError: {mensaje}")
            errores += 1

        mostrar_barra(procesadas, total)

    # Resumen final
    print("\n\nProcesamiento finalizado ✅")
    print("\nResumen:")
    print(f"- Instrucciones válidas: {exitos}")
    print(f"- Instrucciones con error: {errores}")
    print(f"- Total: {total}")


# ----------------------------
# Programa principal
# ----------------------------
if __name__ == "__main__":
    procesar_archivo("programa.txt")
