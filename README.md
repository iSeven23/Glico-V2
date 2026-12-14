# Glico V2

Glico V2 è una semplice applicazione desktop sviluppata in Python. All'avvio
apre una finestra grafica centrata sullo schermo, con tema impostato
automaticamente in base alle impostazioni di sistema.

L'applicazione usa [CustomTkinter](https://customtkinter.tomsch.com/) per
creare l'interfaccia grafica.

## Requisiti

- Python 3.10 o successivo
- `customtkinter`

## Installazione

Clona il repository e spostati nella cartella del progetto:

```bash
git clone https://github.com/iSeven23/Glico-V2.git
cd Glico-V2
```

Installa la dipendenza richiesta:

```bash
python -m pip install customtkinter
```

## Avvio

Avvia l'applicazione dalla cartella del progetto:

```bash
python main.py
```

All'avvio viene aperta una finestra di **1024 x 724 pixel**, centrata sullo
schermo. Se le dimensioni configurate non sono valide, viene applicato il
fallback **800 x 600 pixel**.

## Struttura del progetto

- `main.py`: punto di ingresso dell'applicazione; crea l'istanza di `App` e
  avvia il ciclo principale.
- `window_manager.py`: contiene la classe `App`, basata su `ctk.CTk`, e
  gestisce titolo, tema, dimensioni e posizionamento della finestra.
- `README.md`: documentazione del progetto.

## Configurazione della finestra

La configurazione iniziale viene eseguita in `main.py` tramite
`app.setup(...)`:

```python
app.setup(app=app, app_size="1024x724", app_title="Glico V2")
```

Il tema predefinito è `system`, quindi segue il tema chiaro o scuro del
sistema operativo. È possibile modificare la configurazione passando un
altro valore di `app_theme` al metodo `setup`.

## Stato del progetto

La versione attuale costituisce la base dell'applicazione: apre una finestra
desktop configurata, ma non contiene ancora funzionalità applicative o
contenuti aggiuntivi.
