"""
Modül 1 - PageRank (Sorumlu: Ceren Bilgiç)

Rastgele gezen kullanıcı modeli (Markov zinciri):
  - α olasılıkla bulunduğu sayfadaki linklerden birine rastgele tıklar
  - (1 - α) olasılıkla herhangi bir sayfaya "ışınlanır" (teleportation)

Power Iteration:  r(t+1) = α · r(t) · M  +  (1 - α) / N
"""
import numpy as np


def transition_matrix(A, fix_dead_ends=True):
    """
    Komşuluk matrisini satır-stokastik geçiş matrisine çevirir:
        M[i][j] = 1 / (i'nin çıkış linki sayısı)   (i -> j linki varsa)

    fix_dead_ends=True ise çıkış linki olmayan sayfalardan
    tüm sayfalara eşit olasılıkla gidilir (dead end çözümü).
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[0]
    out_deg = A.sum(axis=1)
    M = np.zeros_like(A)
    for i in range(n):
        if out_deg[i] > 0:
            M[i] = A[i] / out_deg[i]
        elif fix_dead_ends:
            M[i] = 1.0 / n
        # fix_dead_ends=False ise satır sıfır kalır -> puan sızar
    return M


def pagerank(A, alpha=0.85, tol=1e-8, max_iter=1000, fix_dead_ends=True):
    """
    PageRank'i power iteration ile hesaplar.

    Parametreler
        A            : komşuluk matrisi
        alpha        : sönümleme faktörü (1.0 -> teleportation yok)
        tol          : yakınsama eşiği (iki adım arasındaki L1 farkı)
        fix_dead_ends: dead end sayfalarını düzelt

    Döndürür
        r       : PageRank vektörü
        history : her iterasyondaki L1 farkı (yakınsama grafiği için)
        scores  : her iterasyondaki r vektörü (puanların değişimini çizmek için)
    """
    M = transition_matrix(A, fix_dead_ends)
    n = M.shape[0]
    r = np.full(n, 1.0 / n)          # başlangıç: herkes eşit
    history, scores = [], [r.copy()]

    for _ in range(max_iter):
        r_new = alpha * (r @ M) + (1 - alpha) / n
        diff = np.abs(r_new - r).sum()
        history.append(diff)
        r = r_new
        scores.append(r.copy())
        if diff < tol:
            break
    return r, history, np.array(scores)


def print_ranking(r, names, title="PageRank"):
    print(f"\n{title}")
    print("-" * 34)
    for rank, i in enumerate(np.argsort(-r), 1):
        print(f"{rank:2d}. {names[i]:<12} {r[i]:.4f}")
    print(f"Toplam: {r.sum():.4f}")


if __name__ == "__main__":
    from graph import normal_graph, spider_trap_graph, dead_end_graph

    A, names = normal_graph()
    r, hist, _ = pagerank(A, alpha=0.85)
    print_ranking(r, names, f"Normal grafik (α=0.85, {len(hist)} iterasyon)")

    A, names = spider_trap_graph()
    r, _, _ = pagerank(A, alpha=1.0)
    print_ranking(r, names, "Spider trap - teleportation YOK (α=1.0)")
    r, _, _ = pagerank(A, alpha=0.85)
    print_ranking(r, names, "Spider trap - teleportation VAR (α=0.85)")

    A, names = dead_end_graph()
    r, _, _ = pagerank(A, alpha=0.85, fix_dead_ends=False)
    print_ranking(r, names, "Dead end - düzeltme YOK (puan sızıyor)")
    r, _, _ = pagerank(A, alpha=0.85, fix_dead_ends=True)
    print_ranking(r, names, "Dead end - düzeltme VAR")
