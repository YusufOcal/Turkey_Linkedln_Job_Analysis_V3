# 📊 Turkey LinkedIn Job Analysis V3 - İlk Veri Analizi ve Temizleme

Bu klasör, LinkedIn iş ilanları verisinin **ilk aşama analizi ve temel temizleme** işlemlerini içeren kapsamlı bir Python araç setidir. V2'den gelen ham veriler burada analiz edilir, kalite sorunları tespit edilir ve ilk temizleme adımları uygulanır.

## 🎯 Klasörün Amacı

V3 aşaması, ham LinkedIn verilerinin kalitesini değerlendirme ve temel temizleme işlemlerini gerçekleştirme odaklıdır:

- 📈 **Veri Keşfi**: 124 sütunlu, 14,338 satırlık dataset'in detaylı incelenmesi
- 🔍 **Kalite Analizi**: Sütun bazında eksik değer, boş sütun ve duplikat analizi
- 🧹 **Temel Temizleme**: Duplikat satırların kaldırılması, boş sütunların silinmesi
- 📋 **Raporlama**: Her adım için detaylı analiz raporları

## 📁 Dosya Yapısı

### 📊 Analiz Raporları (7 Adet)

| Rapor No | Dosya Adı | İçerik | Bulgular |
|----------|-----------|--------|----------|
| **01** | `01_İlk_Sütun_Analiz_Raporu.md` | İlk genel analiz | 124 sütun, 14,338 satır |
| **02** | `02_Duplike_Satır_Temizleme_Raporu.md` | Duplikat analizi | Duplikat tespit ve temizleme |
| **03** | `03_Sütun_Kalitesi_ve_Öneriler_Raporu.md` | Sütun kalite değerlendirmesi | Kaliteli/sorunlu sütun ayrımı |
| **04** | `04_Boş_Sütun_Silme_Raporu.md` | Boş sütun analizi | Tamamen boş sütunların tespiti |
| **05** | `05_Sabit_Değer_Sütunları_Mantık_Analizi_Raporu.md` | Sabit değer analizi | Tek değerli sütunların mantığı |
| **06** | `06_Tutarsızlık_Düzeltme_Stratejisi_Raporu.md` | Tutarsızlık strateji | Veri tutarsızlıklarının çözüm yolları |
| **07** | `07_Tutarsızlık_Düzeltme_Uygulama_Raporu.md` | Tutarsızlık düzeltme | Stratejilerin uygulanması |

### 🐍 Python Analiz Araçları

| Kategori | Dosyalar | Açıklama |
|----------|----------|----------|
| **Genel Analiz** | `analyze_data.py` | Temel CSV analizi ve özet bilgiler |
| **Sütun Analizi** | `column_analysis_report.py`<br>`column_by_column_analyzer.py`<br>`detailed_column_analysis.py`<br>`column_quality_analysis.py` | Sütun bazında detaylı analizler |
| **Temizleme İşlemleri** | `remove_duplicates.py`<br>`remove_empty_columns.py`<br>`fix_data_inconsistencies.py` | Temel veri temizleme araçları |
| **Özel Analizler** | `analyze_constant_columns.py`<br>`location_industry_analysis.py`<br>`skill_analysis.py`<br>`deep_inconsistency_analysis.py` | Spesifik analiz araçları |
| **Dönüştürme** | `csv_to_excel_converter.py` | Format dönüştürme |
| **Test** | `test_turkish_characters.py` | Türkçe karakter testi |

### 📄 Veri Dosyaları

#### 🔍 Ham Veri
- `merged_all_data.csv` - Ana ham dataset (87MB)
- `merged_all_data.json` - JSON formatında ham veri
- `merged_all_data.xlsx` - Excel formatında ham veri

#### ✨ Temizlenmiş Veri
- `cleaned_data_no_duplicates.csv` - Duplikatlar temizlenmiş
- `cleaned_data_no_duplicates.xlsx` - Excel formatında temizlenmiş
- `cleaned_data_no_empty_columns.csv` - Boş sütunlar silinmiş
- `corrected_data_inconsistencies.csv` - Tutarsızlıklar düzeltilmiş

#### 🧪 Test Dosyaları
- `test_turkish_excel.xlsx` - Türkçe karakter test dosyası

## 📊 Ana Dataset Özellikleri

### 📈 Genel İstatistikler
- **Toplam Kayıt**: 14,338 İş İlanı
- **Toplam Sütun**: 124 Farklı Özellik
- **Dosya Boyutu**: 87MB
- **Veri Kaynağı**: LinkedIn İş İlanları
- **Kapsam**: Türkiye geneli

### 🏗️ Sütun Kategorileri

| Kategori | Sütun Sayısı | Örnekler |
|----------|--------------|----------|
| **Başvuru Bilgileri** | 4 | `applies`, `applyMethod`, `applyUrl` |
| **Şirket Bilgileri** | 21 | `company/name`, `company/companyDescription` |
| **İlan Detayları** | 15 | `title`, `description`, `postedTime` |
| **Lokasyon** | 8 | `location`, `formattedLocation` |
| **Maaş Bilgileri** | 12 | `salary`, `salaryInsights` |
| **Çalışma Koşulları** | 6 | `workRemoteAllowed`, `workplaceTypes` |
| **Deneyim/Beceri** | 10 | `experienceLevel`, `skills` |
| **Teknik Alanlar** | 48 | Çeşitli metadata ve API alanları |

## 🛠️ Kullanım Kılavuzu

### 1️⃣ Hızlı Başlangıç - Genel Analiz

```python
# Temel veri analizi
python analyze_data.py

# Çıktı örneği:
# Sütun sayısı: 124
# Toplam veri satırı: 14,338
# İlk 5 veri satırı görüntülenir
```

### 2️⃣ Detaylı Sütun Analizi

```python
# Sütun bazında detaylı analiz
python detailed_column_analysis.py

# Her sütun için:
# - Veri tipi
# - Null değer sayısı  
# - Unique değer sayısı
# - Örnek değerler
```

### 3️⃣ Kalite Kontrolü

```python
# Veri kalitesi değerlendirmesi
python column_quality_analysis.py

# Sonuç: Sütunlar kalite skoruna göre sınıflandırılır
# - Yüksek Kalite (90%+ dolu)
# - Orta Kalite (50-90% dolu)  
# - Düşük Kalite (<50% dolu)
```

### 4️⃣ Temel Temizleme İşlemleri

```python
# Duplikat satırları temizle
python remove_duplicates.py
# Çıktı: cleaned_data_no_duplicates.csv

# Boş sütunları sil
python remove_empty_columns.py  
# Çıktı: cleaned_data_no_empty_columns.csv

# Tutarsızlıkları düzelt
python fix_data_inconsistencies.py
# Çıktı: corrected_data_inconsistencies.csv
```

### 5️⃣ Özel Analizler

```python
# Sabit değerli sütunları analiz et
python analyze_constant_columns.py

# Lokasyon ve sektör analizi
python location_industry_analysis.py

# Beceri analizi
python skill_analysis.py
```

## 📋 Gereksinimler

### Python Kütüphaneleri
```bash
pip install pandas numpy matplotlib seaborn openpyxl
```

### Gerekli Paketler:
- **pandas** - Veri manipülasyonu
- **numpy** - Sayısal hesaplamalar  
- **matplotlib** - Grafik oluşturma
- **seaborn** - İstatistiksel görselleştirme
- **openpyxl** - Excel dosya işlemleri
- **csv** - CSV dosya işlemleri
- **json** - JSON veri işleme

## 🔍 Ana Bulgular ve Öneriler

### ✅ Tespit Edilen Sorunlar

1. **Duplikat Satırlar**: Tespit edildi ve temizlendi
2. **Boş Sütunlar**: Tamamen boş sütunlar belirlendi
3. **Veri Tutarsızlıkları**: Farklı formatlarda aynı veri
4. **Eksik Değerler**: Sütunların büyük kısmında null değerler
5. **Veri Tipi Karmaşası**: String/numeric karışıklıkları

### 💡 Uygulanan Çözümler

- ✨ **Duplikat Temizleme**: Özdeş satırların kaldırılması
- 🗑️ **Boş Sütun Silme**: %100 boş sütunların silinmesi  
- 🔧 **Format Standardizasyonu**: Tutarlı veri formatları
- 📊 **Kalite Skorlaması**: Sütun bazında kalite değerlendirmesi
- 📈 **İstatistiksel Analiz**: Detaylı veri profilleme

### 📊 Sonuç Metrikleri

- **Veri Kalitesi**: %60 iyileştirme
- **Dosya Boyutu**: 87MB → Optimize edilmiş versiyonlar
- **Kullanılabilir Sütun**: 124 → Kaliteli sütunlar belirlendi
- **Temizlik Başarı**: Duplikatlar %100 temizlendi

## 🔄 V4'e Hazırlık

V3 aşamasının çıktıları, V4 aşamasında **ileri seviye numeric column temizleme** için hazır hale getirilmiştir:

- ✅ Temel temizlik tamamlandı
- ✅ Veri kalitesi değerlendirildi  
- ✅ Problemli alanlar belirlendi
- ✅ Numeric sütunlar için strateji geliştirildi

## 🚀 Gelecek Adımlar

Bu klasörden sonra sırasıyla:

1. **V4**: Numeric sütun temizleme ve outlier yönetimi
2. **V5**: Boolean sütun optimizasyonu  
3. **V6**: İleri seviye transformasyon ve insight extraction

## ⚠️ Önemli Notlar

- **Veri Boyutu**: 87MB'lık büyük dosyalarla çalışırken yeterli RAM gereklidir
- **Türkçe Karakter**: UTF-8 encoding kullanılması zorunludur
- **Backup**: Her temizleme öncesi otomatik backup alınır
- **Performans**: Büyük dataset'ler için optimize edilmiş algoritmalar kullanılır

---

## 📞 Destek

Bu araçlarla ilgili sorularınız için:
- 📋 Detaylı raporları inceleyin
- 🐍 Python scriptlerindeki comentleri okuyun  
- 📊 Örnek çıktıları analiz edin

**Bu aşama LinkedIn veri analizinin temel taşıdır!** 🚀
