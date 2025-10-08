import os 

import msvcrt

def clrscr():
    """ Funcion para limpiar la consola """
    os.system('cls')

def getch():
    """
    Muestra un mensaje en la consola y pausa la ejecucion hasta que se presiona cualquier teclas
    fuciona unicamente en sistemas windows
    """
    print("Presione cualquier tecla para continuar...")
    msvcrt.getch()