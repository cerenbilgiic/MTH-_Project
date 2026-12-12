"""
MTH_Project - Ana çalıştırma dosyası

Tüm modülleri sırayla çalıştırır:
  1. PageRank  (Modül 1 - Ceren Bilgiç)
  2. HITS      (Modül 2 - Şevval Türkkan)
  3. Deneyler  (Modül 3 - Elif Ağıl) -> grafikler figures/ klasörüne kaydedilir

Kullanım:
    python main.py
"""
import numpy as np

from graph import normal_graph, spider_trap_graph, dead_end_graph
from pagerank import pagerank, print_ranking
from hits import hits, print_hits
import experiments
import hits_experiments


def section(title):
    print("\n" + "=" * 62)
    print(title)
    print("=" * 62)


def run_pagerank():
    section("MODÜL 1 - PAGERANK")
    A, names = normal_graph()
    r, hist, _ = pagerank(A, alpha=0.85)
    print_ranking(r, names, f"Normal grafik (α=0.85, {len(hist)} iterasyon)")

    A, names = spider_trap_graph()
    print_ranking(pagerank(A, alpha=1.0)[0], names, "Spider trap - teleportation YOK (α=1.0)")
    print_ranking(pagerank(A, alpha=0.85)[0], names, "Spider trap - teleportation VAR (α=0.85)")

    A, names = dead_end_graph()
    print_ranking(pagerank(A, alpha=0.85, fix_dead_ends=False)[0], names, "Dead end - düzeltme YOK")
    print_ranking(pagerank(A, alpha=0.85, fix_dead_ends=True)[0], names, "Dead end - düzeltme VAR")


def run_hits():
    section("MODÜL 2 - HITS")
    A, names = normal_graph()
    hub, auth, hist = hits(A)
    print_hits(hub, auth, names, f"Normal grafik - HITS ({len(hist)} iterasyon)")
    print(f"\nVektör normları: hub={np.linalg.norm(hub):.4f}, authority={np.linalg.norm(auth):.4f}")


def run_experiments():
    section("MODÜL 3 - DENEYLER")
    experiments.exp1_alpha_convergence()
    experiments.exp2_spider_trap()
    experiments.exp3_dead_end()
    experiments.exp4_pagerank_vs_hits()
    hits_experiments.run()


if __name__ == "__main__":
    run_pagerank()
    run_hits()
    run_experiments()
    print("\nTüm sonuçlar üretildi. Grafikler: figures/ klasörü")
