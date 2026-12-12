# MTH_Project — Web Arama ve Bağlantı Analizi (PageRank & HITS)

**Ders:** Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği — Proje 4.3
**Kategori:** Anlamsal Arama ve Bağlantı Analizi

**🔗 Canlı demo (kurulum gerektirmez):** https://mth-project-vxg2al23zjomywz2hxdpmp.streamlit.app/

Bu proje, web sayfalarının birbirine verdiği bağlantılardan yola çıkarak sayfaların önemini ölçen **PageRank** ve **HITS** algoritmalarını Python ve NumPy ile sıfırdan uygulayan bir link analizi simülatörüdür. Spider Trap ve Dead End sorunlarının PageRank'i nasıl bozduğu ve sönümleme faktörünün (α) yakınsama hızına etkisi deneylerle gösterilmiştir.

## Ekip ve Modüller

| Modül | Dosyalar | Sorumlu |
|---|---|---|
| 1. Web grafikleri ve PageRank | `graph.py`, `pagerank.py` | Ceren Bilgiç (23YÖBİ1003) — Ekip Lideri |
| 2. HITS (Hub & Authority) | `hits.py`, `hits_experiments.py` | Şevval Türkkan (23YÖBİ1016) |
| 3. Deneyler ve görselleştirme | `experiments.py`, `figures/` | Elif Ağıl (23YÖBİ1049) |

## Gereksinimler

- **Python 3.9 veya üzeri** (Python 3.9, 3.10, 3.11 ve 3.12 ile çalışır)
- Python kütüphaneleri: `numpy`, `matplotlib`, `streamlit` (sürümler `requirements.txt` dosyasında)
- Harici sistem bağımlılığı, veri indirme adımı, ortam değişkeni veya API anahtarı **yoktur**. Tüm grafikler kod içinde sentetik olarak üretilir.

## Kurulum ve Çalıştırma

### 1. Depoyu klonlayın

```bash
git clone https://github.com/cerenbilgiic/MTH-_Project.git
cd MTH-_Project
```

### 2. Sanal ortam oluşturun ve etkinleştirin

macOS / Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Bağımlılıkları kurun

```bash
pip install -r requirements.txt
```

### 4. Projeyi çalıştırın (ana komut)

```bash
python main.py
```

Bu komut tüm modülleri sırayla çalıştırır: PageRank sonuçlarını, HITS puanlarını ve dört deneyin sonuçlarını terminale yazdırır. Yedi deney grafiğini `figures/` klasörüne kaydeder. Çalışma birkaç saniye sürer.

### 5. Etkileşimli arayüzü açın

```bash
streamlit run app.py
```

Tarayıcıda `http://localhost:8501` adresinde bir arayüz açılır. Aynı arayüz kurulum yapmadan çevrimiçi olarak da açılabilir: https://mth-project-vxg2al23zjomywz2hxdpmp.streamlit.app/ (uygulama bir süre kullanılmazsa uyku moduna geçer, açılış ekranındaki butonla birkaç saniyede uyanır). Kenar çubuğundan hazır grafiklerden birini seçebilir ya da linkleri (`A B` biçiminde) yazarak kendi grafiğinizi oluşturabilirsiniz. α kaydırıcısı ve dead end düzeltmesi değiştirildiğinde PageRank, HITS ve yakınsama grafikleri anında yeniden hesaplanır. Kapatmak için terminalde `Ctrl + C` tuşlarına basın.

### Modülleri tek tek çalıştırmak (isteğe bağlı)

```bash
python pagerank.py          # Modül 1: PageRank (normal, spider trap, dead end)
python hits.py              # Modül 2: HITS hub/authority ve PageRank karşılaştırması
python hits_experiments.py  # Modül 2: HITS'in spider trap ve dead end davranışı
python experiments.py       # Modül 3: Tüm deneyler ve grafikler
```

## Yöntem

**PageRank:** Rastgele gezen kullanıcı modeline (Markov zinciri) dayanır. Kullanıcı α olasılıkla bulunduğu sayfadaki bir linke tıklar, (1 − α) olasılıkla rastgele bir sayfaya ışınlanır (teleportation). Puanlar power iteration ile hesaplanır:

```
r(t+1) = α · r(t) · M + (1 − α) / N
```

Çıkış linki olmayan sayfaların (dead end) satırı tüm sayfalara eşit olasılıkla dağıtılır. Durma eşiği: iki adım arasındaki L1 farkı < 10⁻⁸.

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
MTH-_Project/
├── main.py             # Ana çalıştırma dosyası (tüm modüller)
├── app.py              # Etkileşimli Streamlit arayüzü
├── graph.py            # Örnek web grafikleri (komşuluk matrisi)
├── pagerank.py         # PageRank (power iteration + teleportation)
├── hits.py             # HITS (hub & authority)
├── hits_experiments.py # HITS spider trap / dead end deneyi
├── experiments.py      # Deneyler ve grafik üretimi
├── figures/            # Deney grafikleri (main.py ile yeniden üretilir)
├── requirements.txt    # Python bağımlılıkları
├── .gitignore
└── README.md
```
