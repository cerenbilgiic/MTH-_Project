"""
Modül 2 - HITS (Hyperlink-Induced Topic Search) (Sorumlu: Şevval Türkkan)

Her sayfanın iki puanı vardır:
  - Authority (otorite): iyi hub'ların link verdiği sayfa -> iyi KAYNAK
  - Hub (merkez)       : iyi otoritelere link veren sayfa -> iyi REHBER

Yinelemeli güncelleme (A = komşuluk matrisi):
    a = Aᵀ · h      (bana link veren hub'ların toplamı)
    h = A  · a      (link verdiğim otoritelerin toplamı)
Her adımda iki vektör de birim norma (L2 = 1) bölünür.
"""
import numpy as np


def hits(A, tol=1e-8, max_iter=1000):
    """
    HITS hub ve authority puanlarını hesaplar.

    Döndürür
        hub, auth : birim normlu hub ve authority vektörleri
        history   : her iterasyondaki toplam değişim (yakınsama grafiği için)
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[0]
    hub = np.ones(n) / np.sqrt(n)      # başlangıç: herkes eşit, birim norm
    auth = np.ones(n) / np.sqrt(n)
    history = []

    for _ in range(max_iter):
        new_auth = A.T @ hub
        new_auth /= np.linalg.norm(new_auth)   # birim norm
        new_hub = A @ new_auth
        new_hub /= np.linalg.norm(new_hub)     # birim norm

        diff = np.abs(new_auth - auth).sum() + np.abs(new_hub - hub).sum()
        history.append(diff)
        auth, hub = new_auth, new_hub
        if diff < tol:
            break
    return hub, auth, history


def print_hits(hub, auth, names, title="HITS"):
    print(f"\n{title}")
    print("-" * 44)
    print(f"{'Sayfa':<12} {'Hub':>8} {'Authority':>10}")
    for i in np.argsort(-auth):
        print(f"{names[i]:<12} {hub[i]:>8.4f} {auth[i]:>10.4f}")


if __name__ == "__main__":
    from graph import normal_graph
    from pagerank import pagerank

    A, names = normal_graph()
    hub, auth, hist = hits(A)
    print_hits(hub, auth, names, f"Normal grafik - HITS ({len(hist)} iterasyon)")
    print(f"\nKontrol - vektör normları: hub={np.linalg.norm(hub):.4f}, "
          f"authority={np.linalg.norm(auth):.4f}")

    # PageRank ile karşılaştırma
    pr, _, _ = pagerank(A, alpha=0.85)
    print("\nSıralama karşılaştırması (1 = en önemli)")
    print("-" * 44)
    print(f"{'Sayfa':<12} {'PageRank':>9} {'Authority':>10} {'Hub':>6}")
    pr_rank = {i: r for r, i in enumerate(np.argsort(-pr), 1)}
    au_rank = {i: r for r, i in enumerate(np.argsort(-auth), 1)}
    hu_rank = {i: r for r, i in enumerate(np.argsort(-hub), 1)}
    for i in np.argsort(-pr):
        print(f"{names[i]:<12} {pr_rank[i]:>9} {au_rank[i]:>10} {hu_rank[i]:>6}")
