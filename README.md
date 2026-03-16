# Progetto d'Esame – Analisi di un Sistema di Prenotazione Viaggi

Sistema informatico per la gestione e l'analisi delle prenotazioni di un'agenzia di viaggi online.

## Contenuto del progetto

| File | Descrizione |
|------|-------------|
| `sistema_prenotazioni.py` | Script principale con tutte e 7 le parti |
| `prenotazioni_analizzate.csv` | DataFrame esportato (generato a runtime) |
| `grafico_barre_destinazioni.png` | Incasso totale per destinazione (generato a runtime) |
| `grafico_linee_andamento.png` | Andamento giornaliero degli incassi (generato a runtime) |
| `grafico_torta_vendite.png` | Percentuale vendite per destinazione (generato a runtime) |
| `grafico_combinato_categorie.png` | Incasso medio + durata media per categoria (generato a runtime) |

## Struttura del codice

```
sistema_prenotazioni.py
│
├── PARTE 1 – Variabili e Tipi di Dati
│     Variabili cliente, lista destinazioni, dizionario prezzi medi
│
├── PARTE 2 – Programmazione ad Oggetti (OOP)
│     Classi: Cliente, Viaggio, Prenotazione
│
├── PARTE 3 – NumPy
│     100 prenotazioni simulate, statistiche descrittive
│
├── PARTE 4 – Pandas
│     DataFrame 200 righe, incasso totale, medie, top 3 destinazioni
│
├── PARTE 5 – Matplotlib
│     Grafico a barre, a linee, a torta
│
├── PARTE 6 – Analisi Avanzata
│     Categorizzazione geografica, statistiche per categoria, export CSV
│
└── PARTE 7 – Estensioni
      Top N clienti, grafico combinato barre+linea
```

## Requisiti

- Python 3.10+
- numpy
- pandas
- matplotlib

Installa le dipendenze con:

```bash
pip install numpy pandas matplotlib
```

oppure, se usi un virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate      # macOS/Linux
.venv\Scripts\activate         # Windows

pip install numpy pandas matplotlib
```

## Esecuzione

```bash
python sistema_prenotazioni.py
```

L'output viene stampato a terminale. I 4 grafici PNG e il file CSV vengono salvati nella stessa cartella dello script.

## Output atteso (terminale)

```
============================================================
PARTE 1 – VARIABILI E TIPI DI DATI
============================================================
Cliente:    Mario Rossi
Età:        34
Saldo:      €2500.75
VIP:        True
...

============================================================
Analisi completata. File generati:
  - prenotazioni_analizzate.csv
  - grafico_barre_destinazioni.png
  - grafico_linee_andamento.png
  - grafico_torta_vendite.png
  - grafico_combinato_categorie.png
============================================================
```

## Descrizione delle classi OOP

### `Cliente`
| Attributo | Tipo | Descrizione |
|-----------|------|-------------|
| `nome` | `str` | Nome completo |
| `eta` | `int` | Età anagrafica |
| `vip` | `bool` | Stato VIP (default `False`) |

Metodo `info()` → stampa le informazioni del cliente.

### `Viaggio`
| Attributo | Tipo | Descrizione |
|-----------|------|-------------|
| `destinazione` | `str` | Città di destinazione |
| `prezzo` | `float` | Prezzo base in € |
| `durata` | `int` | Durata in giorni |

### `Prenotazione`
| Attributo | Tipo | Descrizione |
|-----------|------|-------------|
| `cliente` | `Cliente` | Riferimento al cliente |
| `viaggio` | `Viaggio` | Riferimento al viaggio |
| `data_partenza` | `date` | Data di partenza |

Metodo `importo_finale()` → restituisce il prezzo scontato del 10% per i clienti VIP.
Metodo `dettagli()` → stampa il riepilogo completo della prenotazione.

## Categorie geografiche

| Categoria | Destinazioni |
|-----------|-------------|
| Europa | Roma, Parigi, Barcellona, Amsterdam, Berlino |
| Asia | Tokyo, Bangkok, Dubai, Singapore |
| America | New York, Miami, Buenos Aires |
| Africa | Cairo, Marrakech, Zanzibar |
