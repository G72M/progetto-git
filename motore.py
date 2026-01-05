# motore.py
import random

def genera_numero():
    return random.randint(1, 100)

def valuta_tentativo(numero_segreto, tentativo):
    if tentativo < numero_segreto:
        return "Troppo basso!"
    elif tentativo > numero_segreto:
        return "Troppo alto!"
    else:
        return "INDOVINATO!"