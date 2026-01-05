# main.py
import tkinter as tk
import motore  #Importiamo il nuovo motore creato

#All'avvio facciamo generare il numero segreto
numero_segreto = motore.genera_numero()

# Funzione che controlla il numero passandolo al motore
def controlla():
    try:
        #Trasforma il testo della casella (string) in un int
        valore_utente = int(casella_numero.get())
        
        #Usa il file sterno motore per controllare se corrispondono
        messaggio = motore.valuta_tentativo(numero_segreto, valore_utente)
        
        #Uso l'output della funzione del motore per modificare il label del risultato
        testo_risultato.config(text=messaggio)
        
    except ValueError:
        testo_risultato.config(text="Scrivi un numero valido!")

#INTERFACCIA (UGUALE ALLA PRIMA VERSIONE)
finestra = tk.Tk()
finestra.title("Indovina Numero")
finestra.geometry("300x200")

testo_istruzioni = tk.Label(finestra, text="Inserisci un numero da 1 a 100:")
testo_istruzioni.pack(pady=10)

casella_numero = tk.Entry(finestra)
casella_numero.pack()

bottone_invio = tk.Button(finestra, text="Indovina!", command=controlla)
bottone_invio.pack(pady=10)

testo_risultato = tk.Label(finestra, text="In attesa...")
testo_risultato.pack()

finestra.mainloop()