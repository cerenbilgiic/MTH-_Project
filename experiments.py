"""
Modül 3 - Deneyler ve Görselleştirme (Sorumlu: Elif Ağıl)

Deneyler:
  1. Sönümleme faktörü α (0.50, 0.85, 0.99) -> yakınsama hızı
  2. Spider Trap: teleportation yok (α=1.0) vs var (α=0.85)
  3. Dead End: düzeltme yok vs var (toplam puanın sızması)
  4. PageRank vs HITS karşılaştırması
Tüm grafikler figures/ klasörüne kaydedilir.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from graph import normal_graph, spider_trap_graph, dead_end_graph, random_graph
from pagerank import pagerank
from hits import hits

# Grafikler her zaman bu dosyanın yanındaki figures/ klasörüne kaydedilir (göreli yol)
FIG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(FIG_DIR, exist_ok=True)
plt.rcParams.update({"figure.dpi": 120, "axes.grid": True, "grid.alpha": 0.3})


def exp1_alpha_convergence():
    """α değerinin yakınsama hızına etkisi."""
    graphs = [("20 sayfalık rastgele grafik", random_graph(n=20, p=0.15)[0]),
              ("Spider trap'li grafik", spider_trap_graph()[0])]
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    print("\nDeney 1 - α ve yakınsama hızı (tol = 1e-8)")
    print("-" * 50)
    for ax, (title, A) in zip(axes, graphs):
        print(title)
        for alpha in [0.50, 0.85, 0.99]:
            _, hist, _ = pagerank(A, alpha=alpha, max_iter=5000)
            print(f"   α = {alpha:.2f}  ->  {len(hist):4d} iterasyon")
            ax.semilogy(range(1, len(hist) + 1), hist, label=f"α = {alpha} ({len(hist)} iterasyon)", lw=2)
        ax.set_xlabel("İterasyon")
        ax.set_ylabel("L1 farkı (log ölçek)")
        ax.set_title(title)
        ax.legend()
    fig.suptitle("Sönümleme faktörünün yakınsama hızına etkisi")
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/1_alpha_yakinsama.png")
    plt.close()


def exp2_spider_trap():
    """Spider trap'in PageRank'i bozması ve teleportation çözümü."""
    A, names = spider_trap_graph()
    r_no, _, _ = pagerank(A, alpha=1.0)
    r_yes, _, _ = pagerank(A, alpha=0.85)

    x = np.arange(len(names))
    w = 0.38
    plt.figure(figsize=(9, 5))
    plt.bar(x - w / 2, r_no, w, label="Teleportation YOK (α = 1.0)", color="#d9534f")
    plt.bar(x + w / 2, r_yes, w, label="Teleportation VAR (α = 0.85)", color="#3b6ea5")
    plt.xticks(x, names)
    plt.ylabel("PageRank")
    plt.title("Spider Trap: T1–T3 tuzağı ve teleportation çözümü")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/2_spider_trap.png")
    plt.close()

    trap = [names.index(t) for t in ["T1", "T2", "T3"]]
    print("\nDeney 2 - Spider Trap (T1, T2, T3 tuzak)")
    print("-" * 50)
    print(f"Tuzağın topladığı puan, teleportation YOK : %{r_no[trap].sum() * 100:.1f}")
    print(f"Tuzağın topladığı puan, teleportation VAR : %{r_yes[trap].sum() * 100:.1f}")


def exp3_dead_end():
    """Dead end yüzünden toplam puanın sızması."""
    A, _ = dead_end_graph()
    _, _, s_no = pagerank(A, alpha=0.85, fix_dead_ends=False, tol=1e-12, max_iter=40)
    _, _, s_yes = pagerank(A, alpha=0.85, fix_dead_ends=True, tol=1e-12, max_iter=40)

    plt.figure(figsize=(8, 5))
    plt.plot(s_no.sum(axis=1), "o-", label="Düzeltme YOK", color="#d9534f", ms=4)
    plt.plot(s_yes.sum(axis=1), "o-", label="Düzeltme VAR", color="#3b6ea5", ms=4)
    plt.xlabel("İterasyon")
    plt.ylabel("Toplam PageRank")
    plt.ylim(0, 1.1)
    plt.title("Dead End: toplam puanın sızması")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/3_dead_end.png")
    plt.close()

    print("\nDeney 3 - Dead End (E sayfası çıkışsız)")
    print("-" * 50)
    print(f"Toplam puan, düzeltme YOK : {s_no[-1].sum():.4f}")
    print(f"Toplam puan, düzeltme VAR : {s_yes[-1].sum():.4f}")


def exp4_pagerank_vs_hits():
    """Normal grafikte PageRank, Authority ve Hub karşılaştırması + yakınsama."""
    A, names = normal_graph()
    pr, pr_hist, scores = pagerank(A, alpha=0.85)
    hub, auth, hits_hist = hits(A)

    # Puanları aynı ölçeğe getir (toplam = 1) ki yan yana çizilebilsin
    x = np.arange(len(names))
    w = 0.27
    plt.figure(figsize=(10, 5))
    plt.bar(x - w, pr / pr.sum(), w, label="PageRank")
    plt.bar(x, auth / auth.sum(), w, label="Authority")
    plt.bar(x + w, hub / hub.sum(), w, label="Hub")
    plt.xticks(x, names, rotation=20)
    plt.ylabel("Normalize puan (toplam = 1)")
    plt.title("PageRank ve HITS karşılaştırması")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/4_pagerank_vs_hits.png")
    plt.close()

    # PageRank puanlarının iterasyonlar boyunca oturması
    plt.figure(figsize=(8, 5))
    for i, n in enumerate(names):
        plt.plot(scores[:, i], label=n, lw=1.8)
    plt.xlabel("İterasyon")
    plt.ylabel("PageRank")
    plt.title("PageRank puanlarının yakınsaması (α = 0.85)")
    plt.legend(fontsize=8, ncol=2)
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/5_pagerank_puan_yakinsama.png")
    plt.close()

    # PageRank ve HITS yakınsama hızı
    plt.figure(figsize=(8, 5))
    plt.semilogy(range(1, len(pr_hist) + 1), pr_hist, "o-", ms=3, label=f"PageRank ({len(pr_hist)} iterasyon)")
    plt.semilogy(range(1, len(hits_hist) + 1), hits_hist, "s-", ms=3, label=f"HITS ({len(hits_hist)} iterasyon)")
    plt.xlabel("İterasyon")
    plt.ylabel("Değişim (log ölçek)")
    plt.title("PageRank ve HITS yakınsama hızı")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{FIG_DIR}/6_pagerank_hits_yakinsama.png")
    plt.close()

    print("\nDeney 4 - PageRank vs HITS (normal grafik)")
    print("-" * 50)
    print(f"PageRank {len(pr_hist)} iterasyonda, HITS {len(hits_hist)} iterasyonda yakınsadı")


if __name__ == "__main__":
    exp1_alpha_convergence()
    exp2_spider_trap()
    exp3_dead_end()
    exp4_pagerank_vs_hits()
    print("\nGrafikler figures/ klasörüne kaydedildi.")
