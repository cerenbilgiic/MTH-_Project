"""
Modül 2 - HITS deneyleri (Sorumlu: Şevval Türkkan)

Soru: Spider trap ve dead end, PageRank'i bozuyordu. HITS de aynı şekilde etkileniyor mu?
HITS rastgele gezen modeli kullanmadığı için puan bir yerde "sıkışmaz" ya da "sızmaz";
her adımda vektörler birim norma bölündüğü için toplam her zaman korunur.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from graph import spider_trap_graph, dead_end_graph
from pagerank import pagerank
from hits import hits

# Grafikler her zaman bu dosyanın yanındaki figures/ klasörüne kaydedilir (göreli yol)
FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(FIG_DIR, exist_ok=True)


def compare(A, names, title):
    pr_bad, _, _ = pagerank(A, alpha=1.0, fix_dead_ends=False)   # teleportation ve dead end düzeltmesi YOK
    pr_ok, _, _ = pagerank(A, alpha=0.85)                         # düzeltilmiş PageRank
    hub, auth, hist = hits(A)

    print(f"\n{title}  (HITS {len(hist)} iterasyonda yakınsadı)")
    print("-" * 62)
    print(f"{'Sayfa':<6} {'PR (korumasız)':>17} {'PR (α=0.85)':>12} {'Authority':>10} {'Hub':>8}")
    for i, n in enumerate(names):
        print(f"{n:<6} {pr_bad[i]:>17.4f} {pr_ok[i]:>12.4f} {auth[i]:>10.4f} {hub[i]:>8.4f}")
    print(f"{'Toplam':<6} {pr_bad.sum():>17.4f} {pr_ok.sum():>12.4f}"
          f" {'norm=' + format(np.linalg.norm(auth), '.2f'):>10} {'norm=' + format(np.linalg.norm(hub), '.2f'):>8}")
    return pr_bad, pr_ok, auth, hub


def plot(ax, names, pr_bad, pr_ok, auth, title):
    x = np.arange(len(names))
    w = 0.27
    ax.bar(x - w, pr_bad, w, label="PageRank (teleportation ve düzeltme yok)", color="#d9534f")
    ax.bar(x, pr_ok, w, label="PageRank (α = 0.85)", color="#3b6ea5")
    ax.bar(x + w, auth / auth.sum(), w, label="HITS Authority (toplam = 1)", color="#5cb85c")
    ax.set_xticks(x)
    ax.set_xticklabels(names)
    ax.set_title(title)
    ax.grid(axis="y", alpha=0.3)


def run():
    """Deneyi çalıştırır ve figures/7_hits_spider_trap_dead_end.png grafiğini üretir."""
    A1, n1 = spider_trap_graph()
    r1 = compare(A1, n1, "Spider trap grafiği")
    A2, n2 = dead_end_graph()
    r2 = compare(A2, n2, "Dead end grafiği")

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    plot(axes[0], n1, r1[0], r1[1], r1[2], "Spider trap: PageRank ve HITS")
    plot(axes[1], n2, r2[0], r2[1], r2[2], "Dead end: PageRank ve HITS")
    axes[0].set_ylabel("Puan")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=3, fontsize=10)
    plt.tight_layout(rect=(0, 0.07, 1, 1))
    plt.savefig(f"{FIG_DIR}/7_hits_spider_trap_dead_end.png", dpi=120)
    print("\nGrafik kaydedildi: figures/7_hits_spider_trap_dead_end.png")


if __name__ == "__main__":
    run()
