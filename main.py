# main.py
import tkinter as tk

def controlla():
    print("Hai cliccato il bottone!") # Per ora fa solo questo

# 1. Creazione Finestra
finestra = tk.Tk()
finestra.title("Indovina Numero")
finestra.geometry("300x200")

# 2. Iscrizione (Label)
testo_istruzioni = tk.Label(finestra, text="Inserisci un numero da 1 a 100:")
testo_istruzioni.pack(pady=10)

# 3. Casella di input (Entry)
casella_numero = tk.Entry(finestra)
casella_numero.pack()

# 4. Bottone
bottone_invio = tk.Button(finestra, text="Indovina!", command=controlla)
bottone_invio.pack(pady=10)

# 5. Risultato
testo_risultato = tk.Label(finestra, text="...")
testo_risultato.pack()

# Avvio
finestra.mainloop()