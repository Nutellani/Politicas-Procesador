from Process import Process

# DIFERENCIAS ENTRE LAS POLÍTICAS:
#   Prioridad en cola de LISTO: FIFO y MCP
#   QUANTUM de Tiempo de Procesador: RR y DEMÁS

def choosingPolitic():

    option = "validToWhile"
    while(option not in  ("rr", "f", "mcp")): # TODO-> ver como ORDENAR el processes en mcp
        option = input("Que política desea usar??\nRound Robin: rr\nFifo: f\nMas Corto Primero: mcp\n\nIngrese opcion... ")
    return option

def isEmpty(exeMatrix, row, col):
    # Si la columna todavía no existe en esa fila -> está vacía
    if col >= len(exeMatrix[row]):
        return True
    
    value = exeMatrix[row][col]
    # Si es None o si es un string de solo espacios -> está vacía
    return value == None or (isinstance(value, str) and value.strip() == "")

def get_by_name(value_aux):

    for process in processes:
        if (process.name == value_aux):
            return process

    print("Chamaquín, no encontró nada je")
    return None

def has_remaining_gusts(INDEX_EXE, index):

    value_aux = exeMatrix[INDEX_EXE][index].strip()
    process = get_by_name(value_aux)

    how_many_gusts() # TODO -> hacerlo en Process.py
    if process.gusts[]

def startExecution(): # TODO-> comienzo de discriminacion de procesos ...
    
    politic = choosingPolitic() # TODO-> YA ESTÁ AGREGADO, falta ver como agregarlo al proyecto...

    index = processes[0].call

    while(remaining_processes != 0):
        
        # Ver el estado del PROPCESADOR
        if not isEmpty(exeMatrix, INDEX_EXE, index):
            
            if has_remaining_gusts(INDEX_EXE, index):

            #     reply_grid_once()
            # else:
            #     substract_gusts()
            
            # if has_remaining_gusts():
                # reply_grid_once()
                # restar una rafaga

            # elif: hacer/cambiar_estado_del_proceso()
                ...
        
        # TODO -> Hasta aca no hay error ...

        if isEmpty(exeMatrix, INDEX_CALL_IN, index):

            # if is_processing():
                # alargar las llegadas
            # hacer/cambiar_estado_del_proceso()
            # mandar_Proceso_de_Nuevo_a_Listo()
            ...
        
        if isEmpty(exeMatrix, INDEX_BLOCKED, index):

            # if blocked_ones(): (REVISAR LOS 4)
                # if check_gusts_E/S()
                    # reply_grid_once()
                # elif != is_processing():
                    # hacer/cambiar_estado_del_proceso()
                    # mandar_Proceso_de_Bloq_a_Listo()
            ...

        if isEmpty(exeMatrix, INDEX_LISTO, index):

            # TODO-> hacer cola de procesos para LISTO
            # first_in_queue()
            
            ...
        

def fillLlamada(exeMatrix): # TODO->

    aux = 0

    # calls[3] -> es el ultimo valor a rellenar en Llamada: y el +1 es porque se empieza del cero
    for i in range(processes[0].call, processes[3].call + 1):

        exeMatrix[INDEX_CALL_IN].append("     ") # espacio justo para por ej: " 3P1 "
        if i == processes[aux].call:

            if i < 10:
                exeMatrix[INDEX_CALL_IN][i] = f"  {processes[aux].call:<3}"
            elif i < 100:
                exeMatrix[INDEX_CALL_IN][i] = f"  {processes[aux].call:<2} "
            else:
                exeMatrix[INDEX_CALL_IN][i] = f" {processes[aux].call:<2} "

            aux += 1
            
    # TODO-> ver como concatenar lo con el espacio

def showHeaderMatrix(HEADER_MATRIX, exeMatrix):

    # para insertar ambas LISTAS dentro de otra es...
    for i in range(len(HEADER_MATRIX)):
        filaPrint = [HEADER_MATRIX[i], exeMatrix[i]]
        print(filaPrint)

def ask4Gusts():
    gusts = []

    ammount = int(input("De cuántas ráfagas es este proceso?: "))

    for i in range(ammount):
        valor = int(input(f"Ingresa el valor de la ráfaga {i + 1}: "))
        gusts.append(valor)

    return gusts

def createProcess(name):

    newProcess = Process()

    print("\nVa a ingresar datos del proceso " + name)
    newProcess.name = name
    newProcess.call = int(input("En que quantum de tiempo se ingresa este proceso?: "))
    newProcess.gusts = ask4Gusts()

    return newProcess


# ---------- Variables ----------

ENTRY_EXIT = 3  # tiempo predeterminado que demoran los procesos para entrada y salida de datos
S_O_USAGE = 1  # tiempo que hace uso
QUANTUM = 2  # quantum de tiempo para Round Robin
remaining_processes = 4  # bajara de 1 en 1 cunando cada procesos finalicen
total_time_executed = 0  # tiempo total usado del Procesador

INDEX_FINISHED = 0
INDEX_BLOCKED = 1 # 1-4
INDEX_EXE = 5
INDEX_LISTO = 6 # 6-9
INDEX_SO = 10
INDEX_TIME = 11
INDEX_CALL_IN = 12

# ---------- Orden Prioridades ----------

# 1_ Procesador Ocupado - S.O. Ocupado
#                       -> P -> T -> Bloqueado
# 2_ Hay Nuevo?
# 3_ Hay Bloq?
# 4_ Listo -> Exe

# ---------- Matriz CONSTANTE ----------

HEADER_MATRIX = [
    ["Terminado", "      "],
    ["    B    ", " P1   "],
    ["Bloqueado", " P2   "],
    ["    B    ", " P3   "],
    ["    B    ", " P2   "],
    ["         ", " Exe  "],
    ["    L    ", " P1   "],
    ["  Listo  ", " P2   "],
    ["    L    ", " P3   "],
    ["    L    ", " P4   "],
    ["         ", " S.O. "],
    [" Tiempo  ", "      "],
    ["Llamada: ", "      "],
]

# ---------- Matriz De Ejecicion ----------                                                                                                             me jijié

exeMatrix = [
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
    [],
]

# ---------- Comienzo Main ----------

# TODO -> DESCOMENTAR AL FINAL DEL PROYECTO

# p1 = createProcess("P1")
# print(p1)
# p2 = createProcess("P2")
# print(p2)
# p3 = createProcess("P3")
# print(p3)
# p4 = createProcess("P4")
# print(p4)

p1 = Process("P1", 0, [2, 3])
p2 = Process("P2", 2, [3, 1, 2])
p3 = Process("P3", 4, [2, 2])
p4 = Process("P4", 6, [3, 1])

processes = sorted([p1, p2, p3, p4], key=lambda p:p.call )

fillLlamada(exeMatrix)

startExecution()

showHeaderMatrix(HEADER_MATRIX, exeMatrix)

# Veo el estado del PROCESADOR:
# 	Si hay ejecución:
# 		Ver cuantas ráfagas quedan:
# 			Si es que hay q replicar la grilla y restar una ráfaga
# 			Cambiar estado del Proceso:
# 				Mandar el Proceso a (3) bloq, listo o terminado
		
# Ver si hay NUEVO:
# 	Ver si el Procesador sigue ocupado:
# 		Correr los llamados
# 	Cambiar estado del Proceso:
# 		Mandar el Proceso de Nuevo a Listo

# Ver si hay procesos de BLOQ para mandar a LISTO:
# 	Ver si siguen ráfaga de E/S
# 		Continuar las ráfagas
# 		Cambiar el estado del Procesos:
# 			Mandar el Proceso a LISTO

# Ver que Proceso de LISTO mandar a EJECUCIÓN
# 	Discriminación_de_Procesos()
# 		Cambiar el estado del Procesos:
# 			Mandar el Proceso a EJECUCIÓN

# Hacer exeMatrix[INDEX_TIME][i] = index
# Hacer index += 1