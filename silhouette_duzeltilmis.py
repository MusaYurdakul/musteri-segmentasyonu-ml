# -*- coding: utf-8 -*-
"""Duzeltilmis Silhouette grafigi: K=5 ve K=6 isaretli, fark vurgulu."""
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# Slayttan okunan ortalama silhouette degerleri
K = [2, 3, 4, 5, 6, 7, 8, 9, 10]
sil = [0.335, 0.358, 0.404, 0.416, 0.428, 0.417, 0.408, 0.418, 0.407]

GREEN = "#2e9e6b"     # ana cizgi (orijinaldeki yesil ton)
ACCENT = "#1f7a87"    # secim vurgusu (slayttaki teal)
GREY = "#9aa0a6"

fig, ax = plt.subplots(figsize=(9, 5.4), dpi=200)

# Ana egri
ax.plot(K, sil, color=GREEN, linewidth=2.2, marker="o",
        markersize=6, markerfacecolor=GREEN, zorder=3)

# K=5 ve K=6 referans cizgileri
ax.axvline(5, color=ACCENT, linestyle="--", linewidth=1.6, alpha=0.9, zorder=2)
ax.axvline(6, color=GREY, linestyle="--", linewidth=1.4, alpha=0.8, zorder=2)

# Sectigimiz nokta (K=5) vurgusu
ax.scatter([5], [0.416], s=150, facecolor="white", edgecolor=ACCENT,
           linewidth=2.4, zorder=4)
ax.scatter([5], [0.416], s=40, color=ACCENT, zorder=5)

# Etiketler
ax.annotate("K=5  (seçtiğimiz)\nSilhouette = 0.416",
            xy=(5, 0.416), xytext=(5.15, 0.372),
            color=ACCENT, fontsize=10.5, fontweight="bold",
            ha="left", va="center")

ax.annotate("K=6  (tepe)\nSilhouette = 0.428",
            xy=(6, 0.428), xytext=(6.35, 0.430),
            color="#555555", fontsize=10, ha="left", va="center")

# Fark vurgusu: ~0.012, gürültü içinde
ax.annotate("", xy=(5, 0.416), xytext=(5, 0.428),
            arrowprops=dict(arrowstyle="<->", color="#c0392b", lw=1.6))
ax.annotate("fark = 0.012\n(~%3, gürültü içinde)",
            xy=(5, 0.422), xytext=(3.0, 0.430),
            color="#c0392b", fontsize=9.5, ha="center", va="center",
            arrowprops=dict(arrowstyle="-", color="#c0392b", lw=1.0, alpha=0.6))

# Eksen / baslik
ax.set_title("Silhouette Skoru vs K  —  K=5 ve K=6 neredeyse eşit",
             fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Küme sayısı (K)", fontsize=11)
ax.set_ylabel("Ortalama Silhouette", fontsize=11)
ax.set_xticks(K)
ax.yaxis.set_major_locator(mticker.MultipleLocator(0.02))
ax.set_ylim(0.325, 0.44)
ax.grid(True, linestyle="-", linewidth=0.6, alpha=0.35)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)

fig.tight_layout()
out = "silhouette_duzeltilmis.png"
fig.savefig(out, dpi=200, bbox_inches="tight")
print("Kaydedildi:", out)
