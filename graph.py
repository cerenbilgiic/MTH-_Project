"""
Modül 1 - Web bağlantı grafikleri (Sorumlu: Ceren Bilgiç)

Grafikler komşuluk matrisi (adjacency matrix) olarak tutulur:
    A[i][j] = 1  ->  i. sayfa j. sayfaya link veriyor
"""
import numpy as np


def edges_to_matrix(n, edges):
    """Kenar listesini (kaynak, hedef) n x n komşuluk matrisine çevirir."""
    A = np.zeros((n, n))
    for i, j in edges:
        A[i, j] = 1
    return A


def normal_graph():
    """8 sayfalık sorunsuz örnek grafik. Her sayfanın en az bir çıkış linki var."""
    names = ["Ana Sayfa", "Haberler", "Spor", "Teknoloji",
             "Blog", "Hakkımızda", "İletişim", "Arşiv"]
    edges = [
        (0, 1), (0, 2), (0, 3), (0, 5),
        (1, 0), (1, 3), (1, 7),
        (2, 0), (2, 1),
        (3, 0), (3, 1), (3, 4),
        (4, 3), (4, 0),
        (5, 0), (5, 6),
        (6, 0),
        (7, 1), (7, 3),
    ]
    return edges_to_matrix(len(names), edges), names


def spider_trap_graph():
    """
    Spider trap: 5, 6 ve 7. sayfalar sadece birbirine link veriyor, dışarı çıkış yok.
    Rastgele gezen kullanıcı bu gruba girince çıkamaz.
    """
    names = ["A", "B", "C", "D", "E", "T1", "T2", "T3"]
    edges = [
        (0, 1), (0, 2),
        (1, 0), (1, 3),
        (2, 3), (2, 4),
        (3, 0), (3, 5),          # D -> tuzağa giriş
        (4, 0), (4, 1),
        (5, 6), (6, 7), (7, 5),  # tuzak döngüsü
    ]
    return edges_to_matrix(len(names), edges), names


def dead_end_graph():
    """Dead end: 4. sayfanın (E) hiç çıkış linki yok, puan buradan 'sızar'."""
    names = ["A", "B", "C", "D", "E"]
    edges = [
        (0, 1), (0, 2),
        (1, 2), (1, 3),
        (2, 0), (2, 4),
        (3, 0), (3, 4),
        # E (4) hiçbir yere link vermiyor
    ]
    return edges_to_matrix(len(names), edges), names


def random_graph(n=20, p=0.15, seed=42):
    """Rastgele sentetik web grafiği (deneyler için). Dead end olmaması için her sayfaya en az 1 link eklenir."""
    rng = np.random.default_rng(seed)
    A = (rng.random((n, n)) < p).astype(float)
    np.fill_diagonal(A, 0)
    for i in range(n):
        if A[i].sum() == 0:
            j = rng.choice([k for k in range(n) if k != i])
            A[i, j] = 1
    names = [f"P{i}" for i in range(n)]
    return A, names


if __name__ == "__main__":
    A, names = normal_graph()
    print("Normal grafik komşuluk matrisi:")
    print(A.astype(int))
    print("Çıkış linki sayıları:", {n: int(d) for n, d in zip(names, A.sum(axis=1))})
