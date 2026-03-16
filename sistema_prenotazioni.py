"""
Progetto d'Esame – Analisi di un Sistema di Prenotazione Viaggi
Agenzia di viaggi online: gestione prenotazioni, statistiche e visualizzazioni.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import random
from datetime import date, timedelta


# =============================================================================
# PARTE 1 – VARIABILI E TIPI DI DATI
# =============================================================================
print("=" * 60)
print("PARTE 1 – VARIABILI E TIPI DI DATI")
print("=" * 60)

# Informazioni cliente
nome: str = "Mario Rossi"
eta: int = 34
saldo: float = 2500.75
vip: bool = True

print(f"Cliente:    {nome}")
print(f"Età:        {eta}")
print(f"Saldo:      €{saldo:.2f}")
print(f"VIP:        {vip}")

# Lista destinazioni disponibili
destinazioni: list[str] = [
    "Roma", "Parigi", "Barcellona", "Amsterdam", "Berlino",
    "Tokyo", "Bangkok", "Dubai", "Singapore",
    "New York", "Miami", "Buenos Aires",
    "Cairo", "Marrakech", "Zanzibar"
]

print(f"\nDestinazioni disponibili ({len(destinazioni)}):")
print(", ".join(destinazioni))

# Dizionario destinazione → prezzo medio
prezzi_medi: dict[str, float] = {
    "Roma": 350.0,
    "Parigi": 420.0,
    "Barcellona": 390.0,
    "Amsterdam": 410.0,
    "Berlino": 370.0,
    "Tokyo": 1100.0,
    "Bangkok": 850.0,
    "Dubai": 780.0,
    "Singapore": 950.0,
    "New York": 1250.0,
    "Miami": 1150.0,
    "Buenos Aires": 1400.0,
    "Cairo": 600.0,
    "Marrakech": 550.0,
    "Zanzibar": 700.0,
}

print("\nPrezzi medi per destinazione:")
for dest, prezzo in prezzi_medi.items():
    print(f"  {dest:<15} €{prezzo:.2f}")


# =============================================================================
# PARTE 2 – PROGRAMMAZIONE AD OGGETTI (OOP)
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 2 – PROGRAMMAZIONE AD OGGETTI (OOP)")
print("=" * 60)


class Cliente:
    """Rappresenta un cliente dell'agenzia di viaggi."""

    def __init__(self, nome: str, eta: int, vip: bool = False):
        self.nome = nome
        self.eta = eta
        self.vip = vip

    def info(self) -> None:
        stato = "VIP" if self.vip else "Standard"
        print(f"Cliente: {self.nome} | Età: {self.eta} | Stato: {stato}")


class Viaggio:
    """Rappresenta un viaggio disponibile."""

    def __init__(self, destinazione: str, prezzo: float, durata: int):
        self.destinazione = destinazione
        self.prezzo = prezzo          # prezzo base in €
        self.durata = durata          # durata in giorni

    def __repr__(self) -> str:
        return f"Viaggio({self.destinazione}, €{self.prezzo:.2f}, {self.durata}gg)"


class Prenotazione:
    """Collega un Cliente a un Viaggio e calcola l'importo finale."""

    SCONTO_VIP: float = 0.10  # 10%

    def __init__(self, cliente: Cliente, viaggio: Viaggio, data_partenza: date):
        self.cliente = cliente
        self.viaggio = viaggio
        self.data_partenza = data_partenza

    def importo_finale(self) -> float:
        if self.cliente.vip:
            return self.viaggio.prezzo * (1 - self.SCONTO_VIP)
        return self.viaggio.prezzo

    def dettagli(self) -> None:
        sconto_str = f" (sconto VIP {int(self.SCONTO_VIP*100)}%)" if self.cliente.vip else ""
        print(
            f"Prenotazione:"
            f"\n  Cliente:     {self.cliente.nome} ({'VIP' if self.cliente.vip else 'Standard'})"
            f"\n  Destinazione:{self.viaggio.destinazione}"
            f"\n  Partenza:    {self.data_partenza}"
            f"\n  Durata:      {self.viaggio.durata} giorni"
            f"\n  Prezzo base: €{self.viaggio.prezzo:.2f}"
            f"\n  Importo:     €{self.importo_finale():.2f}{sconto_str}"
        )


# Demo OOP
c1 = Cliente("Mario Rossi", 34, vip=True)
c2 = Cliente("Laura Bianchi", 28, vip=False)
v1 = Viaggio("Parigi", 420.0, 5)
v2 = Viaggio("Tokyo", 1100.0, 10)

p1 = Prenotazione(c1, v1, date(2025, 6, 15))
p2 = Prenotazione(c2, v2, date(2025, 7, 20))

c1.info()
c2.info()
print()
p1.dettagli()
print()
p2.dettagli()


# =============================================================================
# PARTE 3 – NUMPY
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 3 – NUMPY")
print("=" * 60)

rng = np.random.default_rng(seed=42)
prezzi_simulati: np.ndarray = rng.uniform(200, 2000, size=100)

media = prezzi_simulati.mean()
minimo = prezzi_simulati.min()
massimo = prezzi_simulati.max()
dev_std = prezzi_simulati.std()
sopra_media = (prezzi_simulati > media).sum()
perc_sopra = sopra_media / len(prezzi_simulati) * 100

print(f"Prenotazioni simulate: {len(prezzi_simulati)}")
print(f"Prezzo medio:          €{media:.2f}")
print(f"Prezzo minimo:         €{minimo:.2f}")
print(f"Prezzo massimo:        €{massimo:.2f}")
print(f"Deviazione standard:   €{dev_std:.2f}")
print(f"Sopra la media:        {sopra_media} ({perc_sopra:.1f}%)")


# =============================================================================
# PARTE 4 – PANDAS
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 4 – PANDAS")
print("=" * 60)

# Dati di simulazione riproducibili
random.seed(42)
np.random.seed(42)

N = 200  # numero prenotazioni

nomi_clienti = [
    "Mario Rossi", "Laura Bianchi", "Giovanni Verdi", "Anna Ferrari",
    "Luca Esposito", "Sara Ricci", "Marco Colombo", "Elena Conti",
    "Andrea Mancini", "Chiara Greco", "Davide Bruno", "Federica Gallo",
    "Stefano Marino", "Valentina Costa", "Roberto Russo"
]

data_inizio = date(2025, 1, 1)

righe = []
for _ in range(N):
    cliente = random.choice(nomi_clienti)
    dest = random.choice(destinazioni)
    prezzo_base = prezzi_medi[dest]
    # variazione ±20% sul prezzo base
    prezzo = round(prezzo_base * random.uniform(0.80, 1.20), 2)
    giorno = data_inizio + timedelta(days=random.randint(0, 364))
    durata = random.randint(3, 14)
    # sconto VIP casuale al 30% dei clienti
    is_vip = random.random() < 0.30
    incasso = round(prezzo * (0.90 if is_vip else 1.0), 2)
    righe.append({
        "Cliente": cliente,
        "Destinazione": dest,
        "Prezzo": prezzo,
        "Giorno_Partenza": giorno,
        "Durata": durata,
        "Incasso": incasso,
        "VIP": is_vip,
    })

df = pd.DataFrame(righe)

# Statistiche Pandas
incasso_totale = df["Incasso"].sum()
incasso_medio_dest = df.groupby("Destinazione")["Incasso"].mean().sort_values(ascending=False)
top3_dest = df["Destinazione"].value_counts().head(3)

print(f"Incasso totale agenzia: €{incasso_totale:,.2f}")
print("\nIncasso medio per destinazione:")
print(incasso_medio_dest.to_string())
print("\nTop 3 destinazioni più vendute:")
print(top3_dest.to_string())


# =============================================================================
# PARTE 5 – MATPLOTLIB
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 5 – MATPLOTLIB (grafici salvati su file)")
print("=" * 60)

incasso_per_dest = df.groupby("Destinazione")["Incasso"].sum().sort_values(ascending=False)
vendite_per_dest = df["Destinazione"].value_counts()
andamento_giornaliero = (
    df.groupby("Giorno_Partenza")["Incasso"]
    .sum()
    .sort_index()
)

# --- Grafico 1: barre – incasso per destinazione ---
fig1, ax1 = plt.subplots(figsize=(12, 5))
bars = ax1.bar(
    incasso_per_dest.index,
    incasso_per_dest.values,
    color=plt.cm.tab20.colors[:len(incasso_per_dest)]
)
ax1.set_title("Incasso totale per destinazione", fontsize=14, fontweight="bold")
ax1.set_xlabel("Destinazione")
ax1.set_ylabel("Incasso (€)")
ax1.tick_params(axis="x", rotation=45)
for bar in bars:
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 50,
        f"€{bar.get_height():,.0f}",
        ha="center", va="bottom", fontsize=7
    )
plt.tight_layout()
plt.savefig("grafico_barre_destinazioni.png", dpi=150)
plt.close()
print("Salvato: grafico_barre_destinazioni.png")

# --- Grafico 2: linee – andamento giornaliero incassi ---
fig2, ax2 = plt.subplots(figsize=(14, 4))
ax2.plot(
    andamento_giornaliero.index,
    andamento_giornaliero.values,
    color="steelblue", linewidth=1.2, alpha=0.85
)
ax2.fill_between(
    andamento_giornaliero.index,
    andamento_giornaliero.values,
    alpha=0.15, color="steelblue"
)
ax2.set_title("Andamento giornaliero degli incassi (2025)", fontsize=14, fontweight="bold")
ax2.set_xlabel("Data")
ax2.set_ylabel("Incasso giornaliero (€)")
plt.tight_layout()
plt.savefig("grafico_linee_andamento.png", dpi=150)
plt.close()
print("Salvato: grafico_linee_andamento.png")

# --- Grafico 3: torta – percentuale vendite per destinazione ---
fig3, ax3 = plt.subplots(figsize=(9, 9))
wedges, texts, autotexts = ax3.pie(
    vendite_per_dest.values,
    labels=vendite_per_dest.index,
    autopct="%1.1f%%",
    startangle=140,
    colors=plt.cm.tab20.colors[:len(vendite_per_dest)]
)
ax3.set_title("Percentuale vendite per destinazione", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("grafico_torta_vendite.png", dpi=150)
plt.close()
print("Salvato: grafico_torta_vendite.png")


# =============================================================================
# PARTE 6 – ANALISI AVANZATA
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 6 – ANALISI AVANZATA")
print("=" * 60)

# Mappa destinazione → categoria geografica
categoria_per_dest: dict[str, str] = {
    "Roma": "Europa",
    "Parigi": "Europa",
    "Barcellona": "Europa",
    "Amsterdam": "Europa",
    "Berlino": "Europa",
    "Tokyo": "Asia",
    "Bangkok": "Asia",
    "Dubai": "Asia",
    "Singapore": "Asia",
    "New York": "America",
    "Miami": "America",
    "Buenos Aires": "America",
    "Cairo": "Africa",
    "Marrakech": "Africa",
    "Zanzibar": "Africa",
}

df["Categoria"] = df["Destinazione"].map(categoria_per_dest)

incasso_per_categoria = df.groupby("Categoria")["Incasso"].sum().sort_values(ascending=False)
durata_media_categoria = df.groupby("Categoria")["Durata"].mean().round(2)

print("Incasso totale per categoria:")
for cat, val in incasso_per_categoria.items():
    print(f"  {cat:<10} €{val:,.2f}")

print("\nDurata media dei viaggi per categoria (giorni):")
for cat, val in durata_media_categoria.items():
    print(f"  {cat:<10} {val:.2f} gg")

# Salvataggio CSV
csv_path = "prenotazioni_analizzate.csv"
df.to_csv(csv_path, index=False, encoding="utf-8-sig")
print(f"\nDataFrame salvato in: {csv_path}")


# =============================================================================
# PARTE 7 – ESTENSIONI
# =============================================================================
print("\n" + "=" * 60)
print("PARTE 7 – ESTENSIONI")
print("=" * 60)


def top_n_clienti(dataframe: pd.DataFrame, n: int = 5) -> pd.Series:
    """Restituisce i N clienti con più prenotazioni."""
    return dataframe["Cliente"].value_counts().head(n)


print(f"Top 5 clienti per numero di prenotazioni:")
print(top_n_clienti(df, 5).to_string())

# --- Grafico combinato: barre + linea per categoria ---
incasso_medio_cat = df.groupby("Categoria")["Incasso"].mean().sort_values(ascending=False)
durata_media_cat = df.groupby("Categoria")["Durata"].mean().loc[incasso_medio_cat.index]

fig4, ax_bar = plt.subplots(figsize=(9, 5))
categorie = incasso_medio_cat.index.tolist()
x = np.arange(len(categorie))
width = 0.55

bars = ax_bar.bar(
    x, incasso_medio_cat.values, width=width,
    color=["#4C72B0", "#DD8452", "#55A868", "#C44E52"],
    label="Incasso medio (€)", zorder=2
)
ax_bar.set_ylabel("Incasso medio (€)", color="#4C72B0")
ax_bar.tick_params(axis="y", labelcolor="#4C72B0")
ax_bar.set_xticks(x)
ax_bar.set_xticklabels(categorie)
ax_bar.set_title(
    "Incasso medio e durata media dei viaggi per categoria",
    fontsize=13, fontweight="bold"
)

# asse secondario per la linea
ax_line = ax_bar.twinx()
ax_line.plot(
    x, durata_media_cat.values,
    color="crimson", marker="o", linewidth=2.5,
    markersize=8, label="Durata media (gg)", zorder=3
)
ax_line.set_ylabel("Durata media (giorni)", color="crimson")
ax_line.tick_params(axis="y", labelcolor="crimson")

# legenda combinata
lines1, labels1 = ax_bar.get_legend_handles_labels()
lines2, labels2 = ax_line.get_legend_handles_labels()
ax_bar.legend(lines1 + lines2, labels1 + labels2, loc="upper right")

plt.tight_layout()
plt.savefig("grafico_combinato_categorie.png", dpi=150)
plt.close()
print("\nSalvato: grafico_combinato_categorie.png")

print("\n" + "=" * 60)
print("Analisi completata. File generati:")
print("  - prenotazioni_analizzate.csv")
print("  - grafico_barre_destinazioni.png")
print("  - grafico_linee_andamento.png")
print("  - grafico_torta_vendite.png")
print("  - grafico_combinato_categorie.png")
print("=" * 60)
