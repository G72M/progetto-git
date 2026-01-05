------------------------------------------------------------
STRUTTURA DEL PROGETTO
------------------------------------------------------------

- main.py:   Gestisce l'Interfaccia Grafica (Frontend).
- motore.py: Contiene la logica matematica del gioco (Backend).

------------------------------------------------------------
GUIDA AI COMANDI GIT & GITHUB USATI
------------------------------------------------------------

1. CONFIGURAZIONE E INIZIO
   
   > git init
     Cosa fa: Crea una nuova repository locale.
     In pratica: Dice al computer: "Da ora tieni d'occhio questa cartella e segnati ogni modifica".

   > git config --global user.name "Nome"
     Cosa fa: Imposta il tuo nome utente.
     In pratica: Firma il tuo lavoro, così si sa chi ha fatto cosa.

2. SALVARE IL LAVORO (Il ciclo della vita)

   > git status
     Cosa fa: Mostra lo stato dei file (modificati, nuovi, pronti).
     In pratica: È come chiedere a Git: "Che succede? Cosa ho cambiato?"

   > git add .
     Cosa fa: Aggiunge tutti i file modificati all'area di staging.
     In pratica: "Prepara tutto quello che ho fatto per il salvataggio".

   > git commit -m "Messaggio"
     Cosa fa: Salva le modifiche con un messaggio.
     In pratica: È il "Punto di Salvataggio". Il messaggio serve a ricordare cosa hai fatto.

3. LAVORARE IN PARALLELO (Branching)

   > git checkout -b nome-branch
     Cosa fa: Crea un nuovo ramo e ci si sposta sopra.
     In pratica: Crea un "universo parallelo" dove fare esperimenti senza rompere il codice principale.

   > git checkout main
     Cosa fa: Torna al ramo principale.
     In pratica: "Ok, basta esperimenti, torniamo alla versione ufficiale".

   > git merge nome-branch
     Cosa fa: Unisce le modifiche di un ramo dentro quello attuale.
     In pratica: Fonde le novità del ramo sperimentale nel progetto reale.

4. ANDARE ONLINE (GitHub)

   > git remote add origin https://...
     Cosa fa: Collega la cartella sul PC al server di GitHub.
     In pratica: Crea il ponte tra il tuo computer e il Cloud.

   > git push -u origin main
     Cosa fa: Carica i commit locali su GitHub.
     In pratica: "Spedisci tutto su internet!"

5. VEDERE LE VECCHIE VERSIONI
   Git ti permette di vedere anche le versioni passate

   > git log --oneline
     Cosa fa: Mostra la lista di tutti i salvataggi (commit) fatti.
     In pratica: Ti fa vedere la "cronologia" con dei codici univoci
     (es. a1b2c3d) accanto a ogni messaggio.

   > git checkout <codice_commit>
     Cosa fa: Ti riporta esattamente a quel punto della storia.
     I file nella cartella cambieranno istantaneamente per tornare com'erano in quel momento.

   > git checkout main
     Cosa fa: Ti riporta all'ultimo salvataggio del ramo principale.
     In pratica: "Ritorno al futuro" (torni alla versione attuale).