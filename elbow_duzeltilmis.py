# -*- coding: utf-8 -*-
"""Duzeltilmis Dirsek (Elbow) grafigi: K=5 dirsek noktasi net isaretli."""
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# Slayttan okunan inertia / WCSS degerleri
K = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
wcss = [600, 390, 295, 205, 168, 133, 117, 103, 92, 80]

RED = "#e23b54"       # ana cizgi (orijinaldeki kirmizi ton)
ACCENT = "#1f7a87"    # secim vurgusu (slayttaki teal)

fig, ax = plt.subplots(figsize=(9, 5.4), dpi=200)

# Ana egri
ax.plot(K, wcss, color=RED, linewidth=2.2, marker="o",
        markersize=6, markerfacecolor=RED, zorder=3)

# K=5 dirsek referans cizgisi
ax.axvline(5, color=ACCENT, linestyle="--", linewidth=1.6, alpha=0.9, zorder=2)

# Sectigimiz nokta (K=5) vurgusu
ax.scatter([5], [168], s=170, facecolor="white", edgecolor=ACCENT,
           linewidth=2.6, zorder=4)
ax.scatter([5], [168], s=45, color=ACCENT, zorder=5)

# Dirsek etiketi
ax.annotate("K=5  →  DİRSEK\n(düşüş burada yavaşlıyor)",
            xy=(5, 168), xytext=(6.0, 300),
            color=ACCENT, fontsize=11, fontweight="bold",
            ha="left", va="center",
            arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.8))

# Bolge aciklamalari
ax.annotate("dik düşüş\n(her grup çok kazandırıyor)",
            xy=(2.5, 320), xytext=(2.5, 470),
            color="#555555", fontsize=9.5, ha="center", va="center")
ax.annotate("düzleşme\n(yeni grup kazanç getirmiyor)",
            xy=(7.5, 100), xytext=(7.8, 230),
            color="#555555", fontsize=9.5, ha="center", va="center")

# Eksen / baslik
ax.set_title("Dirsek (Elbow) Yöntemi — WCSS / Inertia  (kırılma: K=5)",
             fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Küme sayısı (K)", fontsize=11)
ax.set_ylabel("Inertia (WCSS)", fontsize=11)
ax.set_xticks(K)
ax.yaxis.set_major_locator(mticker.MultipleLocator(100))
ax.set_ylim(0, 650)
ax.grid(True, linestyle="-", linewidth=0.6, alpha=0.35)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)

fig.tight_layout()
out = "elbow_duzeltilmis.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
print("Kaydedildi:", out)
