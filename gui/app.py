import ctypes
import tkinter as tk
from tkinter import ttk
import os

ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), "libcalc.so")

lib = ctypes.CDLL(ruta)

lib.calcular_imc.argtypes = [ctypes.c_float, ctypes.c_float]
lib.calcular_imc.restype = ctypes.c_float

lib.clasificar_imc.argtypes = [ctypes.c_float]
lib.clasificar_imc.restype = ctypes.c_char_p

lib.frecuencia_maxima.argtypes = [ctypes.c_int]
lib.frecuencia_maxima.restype = ctypes.c_int

frecuencia_maxima = lib.frecuencia_maxima
clasificar_imc = lib.clasificar_imc
calcular_imc = lib.calcular_imc

font = ("Helvetica", 16, "italic")
root = tk.Tk()
root.title("Calculadora de Signos Vitales")
root.geometry("700x500")

edad = tk.StringVar()
altura = tk.StringVar()
peso = tk.StringVar()

tk.Label(root, text="CALCULADORA DE SIGNOS VITALES - R3DMOON", 
         font=font, fg ="white",bg="navy",
         padx = 12, pady=6 ).pack(pady=8)

frame_edad = tk.Frame(root)
frame_edad.pack(anchor="w",padx=20,pady=6)

tk.Label(frame_edad, text="Ingrese su edad.", font=font,
         fg="white", bg = "navy", padx=12,pady=3).pack(anchor="w")
entrada_edad =ttk.Entry(frame_edad, textvariable=edad, font=font)
entrada_edad.pack(anchor="w")


frame_altura=tk.Frame(root)
frame_altura.pack(anchor="w",padx=20,pady=6)

tk.Label(frame_altura,text="Ingrese su altura en metros.", font=font,fg="white", bg="navy",
         padx=12,pady=6).pack(anchor="w")
entrada_altura = ttk.Entry(frame_altura, textvariable=altura, font=font)
entrada_altura.pack(anchor="w")


frame_peso=tk.Frame(root)
frame_peso.pack(anchor="w",padx=20,pady=6)

tk.Label(frame_peso,text="Ingrese su peso en kilogramos.", font=font,fg="white",bg="navy",
         padx=12,pady=9).pack(anchor="w")
entrada_peso = ttk.Entry(frame_peso,textvariable=peso,font=font)
entrada_peso.pack(anchor="w")

frame_resultado = tk.Frame(root)
frame_resultado.pack(anchor="e", padx=20, pady=6)

etiqueta_resultado = tk.Label(frame_resultado, text="", font=font) #osea aca se deja el texto sin llenar para que se llene después(?)
etiqueta_resultado.pack(pady=10)

def calcular():
    try:
        edad_val = int(edad.get())
        peso_val = float(peso.get().replace(",", "."))
        altura_val = float(altura.get().replace(",", "."))
    except ValueError:
        etiqueta_resultado.config(text="El valor ingresado no es válido.", fg="red") #config supongo que cambia el valor de los label
        return #claro

    if peso_val <= 0 or altura_val <= 0 or edad_val <= 0:
        etiqueta_resultado.config(text="Los valores deben ser mayores que cero.", fg="red")
        return

    imc_val = calcular_imc(peso_val, altura_val)
    categoria = clasificar_imc(imc_val).decode() #la función de C devuelve bytes por ser un puntero, tiene que decodearlo python para mostrar lo que significa
    fc_max = frecuencia_maxima(edad_val)

    etiqueta_resultado.config(
        text=f"IMC: {imc_val:.1f} ({categoria})\nFrecuencia máxima: {fc_max} lpm",
        fg="black",
    )

ttk.Button(root, text="Calcular", command=calcular).pack(anchor="w", padx=20, pady=10) #Button tiene el "command" que utiliza una funcion

root.mainloop()