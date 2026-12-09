# MTH_Project — Web Arama ve Bağlantı Analizi (PageRank & HITS)

**Ders:** Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği — Proje 4.3
**Kategori:** Anlamsal Arama ve Bağlantı Analizi

Bu proje, web sayfalarının birbirine verdiği bağlantılardan yola çıkarak sayfaların önemini ölçen **PageRank** ve **HITS** algoritmalarını Python ve NumPy ile sıfırdan uygulayan bir link analizi simülatörüdür. Spider Trap ve Dead End sorunlarının PageRank'i nasıl bozduğu ve sönümleme faktörünün (α) yakınsama hızına etkisi deneylerle gösterilmiştir.

## Ekip ve Modüller

| Modül | Dosyalar | Sorumlu |
|---|---|---|
| 1. Web grafikleri ve PageRank | `graph.py`, `pagerank.py` | Ceren Bilgiç (23YÖBİ1003) — Ekip Lideri |
| 2. HITS (Hub & Authority) | `hits.py`, `hits_experiments.py` | Şevval Türkkan (23YÖBİ1016) |
| 3. Deneyler ve görselleştirme | `experiments.py`, `figures/` | Elif Ağıl (23YÖBİ1049) |

## Kurulum ve Çalıştırma

```bash
python3 -m pip install -r requirements.txt

python3 pagerank.py      # PageRank sonuçları (normal, spider trap, dead end)
python3 hits.py          # HITS hub/authority puanları ve PageRank karşılaştırması
python3 experiments.py   # Tüm deneyler, grafikler figures/ klasörüne kaydedilir
python3 hits_experiments.py  # HITS'in spider trap ve dead end karşısındaki davranışı
```

## Yöntem

**PageRank:** Rastgele gezen kullanıcı modeline (Markov zinciri) dayanır. Kullanıcı α olasılıkla bulunduğu sayfadaki bir linke tıklar, (1 − α) olasılıkla rastgele bir sayfaya ışınlanır (teleportation). Puanlar power iteration ile hesaplanır:

```
r(t+1) = α · r(t) · M + (1 − α) / N
```

**HITS:** Her sayfaya iki puan verilir. Authority sayfanın iyi bir kaynak olup olmadığını, hub iyi kaynaklara link verip vermediğini ölçer. Her adımda `a = Aᵀ·h`, `h = A·a` güncellemesi yapılır ve iki vektör de birim norma (L2 = 1) bölünür.

## Deney Sonuçları

| Deney | Bulgu |
|---|---|
| α ve yakınsama (spider trap'li grafik) | α = 0.50 → 24, α = 0.85 → 101, α = 0.99 → 1622 iterasyon |
| Spider Trap | Teleportation yokken tuzak puanın %100'ünü topluyor, α = 0.85 ile %61'e iniyor |
| Dead End | Düzeltme yokken toplam puan 1.00'dan 0.44'e sızıyor, düzeltilince 1.00'da kalıyor |
| PageRank vs HITS | Sıralamalar benzer. PageRank 24, HITS 23 iterasyonda yakınsıyor |
| HITS ve spider trap | HITS tuzağa düşmüyor: en yüksek authority A'da (0.77), T2 ve T3 sıfır alıyor |
| HITS ve dead end | Puan sızmıyor ama HITS sadece A ve E'ye puan veriyor, B, C, D sıfır alıyor |

### Grafikler

![Alpha yakınsama](figures/1_alpha_yakinsama.png)
![Spider trap](figures/2_spider_trap.png)
![Dead end](figures/3_dead_end.png)
![PageRank vs HITS](figures/4_pagerank_vs_hits.png)
![PageRank puan yakınsaması](figures/5_pagerank_puan_yakinsama.png)
![PageRank ve HITS yakınsama](figures/6_pagerank_hits_yakinsama.png)
![HITS spider trap ve dead end](figures/7_hits_spider_trap_dead_end.png)

## Proje Yapısı

```
MTH_Project/
├── graph.py            # Örnek web grafikleri (komşuluk matrisi)
├── pagerank.py         # PageRank (power iteration + teleportation)
├── hits.py             # HITS (hub & authority)
├── hits_experiments.py # HITS spider trap / dead end deneyi
├── experiments.py      # Deneyler ve grafik üretimi
├── figures/            # Deney grafikleri
├── requirements.txt
└── README.md
```
