"""
MTH_Project - Etkileşimli arayüz (Streamlit)

Çalıştırma:
    streamlit run app.py

Tarayıcıda açılır. Kenar çubuğundan grafik ve parametreler seçilir,
PageRank ve HITS sonuçları anında yeniden hesaplanır.
"""
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

from graph import normal_graph, spider_trap_graph, dead_end_graph, random_graph, edges_to_matrix
from pagerank import pagerank
from hits import hits

st.set_page_config(page_title="PageRank & HITS Simülatörü", layout="wide")

GRAPHS = {
    "Normal grafik (8 sayfa)": normal_graph,
    "Spider trap grafiği": spider_trap_graph,
    "Dead end grafiği": dead_end_graph,
    "Rastgele grafik (20 sayfa)": random_graph,
}
CUSTOM = "Kendi grafiğini oluştur"


# ------------------------------------------------------------------ yardımcılar
def parse_edges(text):
    """'A B' satırlarını (kaynak, hedef) kenar listesine çevirir."""
    names, edges = [], []
    for line in text.strip().splitlines():
        parts = line.replace(",", " ").replace("->", " ").split()
        if len(parts) != 2:
            continue
        for p in parts:
            if p not in names:
                names.append(p)
        edges.append((names.index(parts[0]), names.index(parts[1])))
    return names, edges


def draw_graph(A, names, scores):
    """Sayfaları çember üzerine yerleştirip linkleri ok olarak çizer. Düğüm boyutu = puan."""
    n = len(names)
    ang = np.linspace(0, 2 * np.pi, n, endpoint=False) + np.pi / 2
    pos = np.c_[np.cos(ang), np.sin(ang)]
    fig, ax = plt.subplots(figsize=(6, 6))
    s = scores / scores.max() if scores.max() > 0 else scores
    sizes = 250 + 1800 * s                       # nokta alanı (pt²)
    radius = np.sqrt(sizes) / 2                  # nokta yarıçapı (pt)
    for i in range(n):
        for j in range(n):
            if A[i, j]:
                ax.annotate("", xy=pos[j], xytext=pos[i],
                            arrowprops=dict(arrowstyle="-|>", color="#777", lw=1,
                                            mutation_scale=12,
                                            shrinkA=radius[i] + 2, shrinkB=radius[j] + 3,
                                            connectionstyle="arc3,rad=0.1"))
    ax.scatter(pos[:, 0], pos[:, 1], s=sizes, c=s, cmap="Blues",
               edgecolors="#1f3b63", linewidths=1.2, zorder=3, vmin=-0.2, vmax=1)
    for (x, y), name, sc in zip(pos, names, scores):
        ax.text(x * 1.42, y * 1.42, f"{name}\n{sc:.3f}", ha="center", va="center", fontsize=9)
    ax.set_xlim(-1.7, 1.7)
    ax.set_ylim(-1.7, 1.7)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig


def ranking_table(names, values, label):
    order = np.argsort(-values)
    return {"Sıra": list(range(1, len(names) + 1)),
            "Sayfa": [names[i] for i in order],
            label: [round(float(values[i]), 4) for i in order]}


# ------------------------------------------------------------------ kenar çubuğu
st.sidebar.title("Ayarlar")
choice = st.sidebar.selectbox("Web grafiği", list(GRAPHS) + [CUSTOM])

if choice == CUSTOM:
    text = st.sidebar.text_area(
        "Linkler (her satıra 'kaynak hedef')",
        "A B\nA C\nB C\nC A\nD C",
        height=180,
    )
    names, edges = parse_edges(text)
    if len(names) < 2:
        st.warning("En az iki sayfa ve bir link girin. Örnek satır: A B")
        st.stop()
    A = edges_to_matrix(len(names), edges)
else:
    A, names = GRAPHS[choice]()

alpha = st.sidebar.slider("Sönümleme faktörü α", 0.50, 1.00, 0.85, 0.01,
                          help="α = 1.00 teleportation'ı tamamen kapatır.")
fix = st.sidebar.checkbox("Dead end düzeltmesi", value=True,
                          help="Çıkış linki olmayan sayfaların puanını tüm sayfalara dağıtır.")

# ------------------------------------------------------------------ hesaplama
r, pr_hist, pr_scores = pagerank(A, alpha=alpha, fix_dead_ends=fix, max_iter=5000)
hub, auth, hits_hist = hits(A)

# ------------------------------------------------------------------ sayfa
st.title("PageRank & HITS Bağlantı Analizi Simülatörü")
st.caption("Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği — Proje 4.3 · "
           "Ceren Bilgiç, Şevval Türkkan, Elif Ağıl")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Sayfa sayısı", len(names))
c2.metric("Link sayısı", int(A.sum()))
c3.metric("PageRank iterasyonu", len(pr_hist))
c4.metric("Toplam PageRank", f"{r.sum():.4f}")

dead = [names[i] for i in range(len(names)) if A[i].sum() == 0]
if dead and not fix:
    st.error(f"Dead end: {', '.join(dead)} sayfasının çıkış linki yok. Düzeltme kapalı olduğu için "
             f"toplam puan 1'den {r.sum():.2f}'e sızdı.")
if alpha >= 0.999 and len(pr_hist) >= 5000:
    st.warning("Teleportation kapalı (α = 1.00) ve PageRank yakınsamadı. "
               "Puanlar bir döngüde (spider trap) salınıyor olabilir.")

tab1, tab2, tab3 = st.tabs(["PageRank", "HITS", "Yakınsama"])

with tab1:
    left, right = st.columns([1, 1])
    with left:
        st.subheader("Grafik (düğüm boyutu = PageRank)")
        st.pyplot(draw_graph(A, names, r))
    with right:
        st.subheader("Sıralama")
        st.dataframe(ranking_table(names, r, "PageRank"), hide_index=True)
        fig, ax = plt.subplots(figsize=(6, 3))
        ax.bar(names, r, color="#3b6ea5")
        ax.set_ylabel("PageRank")
        ax.tick_params(axis="x", rotation=30)
        ax.grid(axis="y", alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig)

with tab2:
    st.subheader(f"Hub ve Authority puanları ({len(hits_hist)} iterasyon)")
    left, right = st.columns([1, 1])
    with left:
        order = np.argsort(-auth)
        st.dataframe({"Sayfa": [names[i] for i in order],
                      "Authority": [round(float(auth[i]), 4) for i in order],
                      "Hub": [round(float(hub[i]), 4) for i in order],
                      "PageRank": [round(float(r[i]), 4) for i in order]},
                     hide_index=True)
        st.caption("Authority: iyi kaynak (iyi hub'lardan link alır). "
                   "Hub: iyi rehber (iyi otoritelere link verir). Vektörler birim normludur.")
    with right:
        x = np.arange(len(names))
        w = 0.27
        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.bar(x - w, r / r.sum() if r.sum() else r, w, label="PageRank")
        ax.bar(x, auth / auth.sum(), w, label="Authority")
        ax.bar(x + w, hub / hub.sum(), w, label="Hub")
        ax.set_xticks(x)
        ax.set_xticklabels(names, rotation=30)
        ax.set_ylabel("Normalize puan (toplam = 1)")
        ax.legend(fontsize=8)
        ax.grid(axis="y", alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig)

with tab3:
    left, right = st.columns([1, 1])
    with left:
        st.subheader("Puanların iterasyonlarla değişimi")
        fig, ax = plt.subplots(figsize=(6, 4))
        for i, n in enumerate(names[:12]):
            ax.plot(pr_scores[:, i], label=n, lw=1.6)
        ax.set_xlabel("İterasyon")
        ax.set_ylabel("PageRank")
        ax.legend(fontsize=7, ncol=2)
        ax.grid(alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig)
    with right:
        st.subheader("α değerlerine göre yakınsama hızı")
        fig, ax = plt.subplots(figsize=(6, 4))
        for a in sorted({0.50, 0.85, 0.99, round(alpha, 2)}):
            _, h, _ = pagerank(A, alpha=a, fix_dead_ends=fix, max_iter=5000)
            ax.semilogy(range(1, len(h) + 1), np.maximum(h, 1e-16),
                        label=f"α = {a:.2f} ({len(h)} iter.)",
                        lw=2.5 if a == round(alpha, 2) else 1.4)
        ax.set_xlabel("İterasyon")
        ax.set_ylabel("L1 farkı (log ölçek)")
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3)
        fig.tight_layout()
        st.pyplot(fig)
