# 📊 İŞ İLANLARI VERİ SETİ - İLK SÜTUN ANALİZ RAPORU

**Analiz Tarihi:** 2024  
**Analiz Türü:** İlk Detaylı Sütun Analizi  
**Veri Kaynağı:** merged_all_data.csv  

---

## 📈 GENEL BİLGİLER

- **Toplam sütun sayısı:** 124
- **Toplam veri satırı:** 14,338
- **Veri kaynağı:** LinkedIn İş İlanları
- **Veri formatı:** CSV
- **Dosya boyutu:** 87MB

---

## 📋 SÜTUN KATEGORİLERİ

### 🔍 BAŞVURU BİLGİLERİ (4 sütun)
- `applies` - Başvuru sayısı (Sayısal)
- `applyMethod` - Başvuru yöntemi (ComplexOnsiteApply, OffsiteApply)
- `applyUrl` - Başvuru URL'si
- `applyingInfo/closed` - Başvuru kapalı mı (Boolean)

### 🏢 ŞİRKET BİLGİLERİ (21 sütun)
- `company/name` - Şirket adı
- `company/companyDescription` - Şirket açıklaması
- `company/companyWebsite` - Şirket web sitesi
- `company/logo` - Şirket logosu
- `company/employeeCount` - Çalışan sayısı
- `company/employeeCountRange/start` - Çalışan sayısı aralık başlangıç
- `company/employeeCountRange/end` - Çalışan sayısı aralık bitiş
- `company/industry/0` - Şirket sektörü
- `company/universalName` - Şirket evrensel adı
- Şirket adresi bilgileri:
  - `company/companyAddress/addressCountry` - Ülke
  - `company/companyAddress/addressLocality` - Şehir
  - `company/companyAddress/addressRegion` - Bölge
  - `company/companyAddress/postalCode` - Posta kodu
  - `company/companyAddress/streetAddress` - Cadde adresi

### 💼 İŞ DETAYLARI (25 sütun)
- `title` - İş pozisyon başlığı (100% dolu)
- `descriptionText` - İş açıklaması
- `employmentStatus` - İstihdam durumu
- `formattedEmploymentStatus` - Formatlanmış istihdam durumu
- `formattedExperienceLevel` - Deneyim seviyesi
- `standardizedTitle` - Standartlaştırılmış başlık
- `jobState` - İş durumu
- `workRemoteAllowed` - Uzaktan çalışma izni (Boolean)
- `workplaceTypes/0` - Çalışma şekli (Remote: %89.7, On-site: %7.4, Hybrid: %2.7)
- `easyApply` - Kolay başvuru (Boolean)
- `isPromoted` - Sponsorlu ilan mı
- `isReposted` - Tekrar yayınlanan ilan mı

### 📍 KONUM BİLGİLERİ (6 sütun)
- `formattedLocation` - Formatlanmış konum
- `country` - Ülke
- `location/countryISOCode` - Ülke ISO kodu
- `location/defaultLocalizedName` - Varsayılan yerel ad
- `location/abbreviatedLocalizedName` - Kısaltılmış yerel ad
- `location/entityUrn` - Konum varlık URN'i

### 💰 MAAŞ BİLGİLERİ (18 sütun)
**⚠️ Uyarı: Çok sınırlı veri (%0.6 doluluk oranı)**
- `salary/formattedBaseSalary` - Temel maaş (Örnek: $100K/yr, TRY1M/yr)
- `salary/location` - Maaş lokasyonu (EMEA: %47.6, Türkiye: %36.8)
- `salary/compensationSource` - Maaş kaynağı (JOB_POSTER_PROVIDED)
- `salaryInsights/compensationBreakdown/0/minSalary` - Minimum maaş
- `salaryInsights/compensationBreakdown/0/maxSalary` - Maksimum maaş
- `salaryInsights/compensationBreakdown/0/currencyCode` - Para birimi (USD, TRY)
- `salaryInsights/compensationBreakdown/0/payPeriod` - Ödeme periyodu (YEARLY, HOURLY)
- `salaryInsights/insightExists` - Maaş bilgisi var mı (Boolean)

### 🎯 BECERİLER (14 sütun)
- `skills/0` - Birincil beceri (%100 dolu)
  - En yaygın: Analytical Skills (%9.8), AWS (%6.2), Financial Concepts (%3.9)
- `skills/1` - İkincil beceri (%97.8 dolu)
  - En yaygın: Investment Analysis, Back-End Development, Computer Science
- `skills/2` - Üçüncül beceri (%95.8 dolu)
  - En yaygın: Large Language Models, JavaScript, Negotiation
- `skills/3` - Dördüncü beceri (%93.3 dolu)
- `skills/4` - Beşinci beceri (%91.1 dolu)
- `skills/5` - Altıncı beceri (%83.8 dolu)
- `skills/6` - Yedinci beceri (%81.4 dolu)
- `skills/7` - Sekizinci beceri (%76.8 dolu)
- `skills/8` - Dokuzuncu beceri (%72.7 dolu)
- `skills/9` - Onuncu beceri (%68.5 dolu)
- `skills/10` - On birinci beceri (%2.2 dolu)
- `skills/11` - On ikinci beceri (%0.9 dolu)
- `skills/12` - On üçüncü beceri (%0.1 dolu)
- `skills/13` - On dördüncü beceri (%0.1 dolu)

### 👤 İŞE ALIM UZMANI (7 sütun)
**Doluluk oranı: %36.1**
- `recruiter/name` - İşe alım uzmanı adı
- `recruiter/headline` - Uzman başlığı
- `recruiter/profileUrl` - Profil URL'si
- `recruiter/profilePictureUrl` - Profil fotoğrafı URL'si
- `recruiter/connectionType` - Bağlantı türü (3rd: %77.6, 3rd+: %21.1, 2nd: %1.4)
- `recruiter/isPremium` - Premium üye mi (Hepsi False)
- `recruiter/primaryInsight` - Birincil bilgi ("Job poster": %98.5)

### 📅 YAYIN BİLGİLERİ (4 sütun)
- `postedAt` - Yayınlanma tarihi
- `postedAtTimestamp` - Yayınlanma zaman damgası
- `expireAt` - Son başvuru tarihi
- `views` - Görüntülenme sayısı (Ortalama değer aralığı geniş)

### 🔧 TEKNIK ALANLAR (15 sütun)
LinkedIn sisteminin dahili referans kodları:
- `id` - İlan benzersiz kimliği
- `company/entityUrn` - Şirket varlık URN'i
- `location/entityUrn` - Konum varlık URN'i
- `salary/entityUrn` - Maaş varlık URN'i
- `posterId` - Yayınlayan kişi kimliği
- Diğer teknik referans kodları

---

## 📊 ÖNEMLİ BULGULAR

### ✅ Güçlü Veri Alanları
- **%100 dolu:** İş başlıkları, şirket adları, çalışma şekli bilgileri
- **%90+ dolu:** Temel beceriler (skills/0-4), şirket bilgileri
- **Uzaktan çalışma:** %89.7'si uzaktan çalışma imkanı sunuyor

### 📈 İş Piyasası Trendleri
- **En yaygın pozisyon:** Software Engineer (%7.5)
- **En çok aranan beceriler:** 
  1. Analytical Skills (%9.8)
  2. Amazon Web Services (AWS) (%6.2)
  3. .NET Framework (%3.4)
  4. Back-End Web Development (%3.4)
- **Teknoloji odaklı:** Yazılım geliştirme pozisyonları dominant

### 🌍 Coğrafi Dağılım
- **EMEA Bölgesi:** %47.6
- **Türkiye:** %36.8  
- **Ankara, Türkiye:** %6.8
- **Adana, Türkiye:** %1.9

### ⚠️ Sınırlı Veri Alanları
- **Maaş bilgisi:** Sadece %0.6'sında mevcut (6/1000 örnekte)
- **Yan haklar:** Çoğunlukla boş
- **İleri seviye beceriler:** skills/10+ çok sınırlı veri

---

## 🔍 VERİ KALİTESİ DEĞERLENDİRMESİ

### Yüksek Kalite (>90% dolu)
- ✅ İş başlıkları ve açıklamaları
- ✅ Şirket temel bilgileri
- ✅ Çalışma koşulları
- ✅ Temel beceriler (skills/0-4)
- ✅ Konum bilgileri

### Orta Kalite (30-90% dolu)
- 🔶 İşe alım uzmanı bilgileri (%36.1)
- 🔶 Ek beceriler (skills/5-9)
- 🔶 Başvuru detayları

### Düşük Kalite (<10% dolu)
- ❌ Maaş bilgileri (%0.6)
- ❌ Yan haklar
- ❌ İleri seviye beceriler (skills/10+)

---

## 💡 ÖZEL BULGULAR

1. **Veri Kaynağı Güvenilirliği:** LinkedIn'den otomatik toplanan veriler tutarlı yapıda
2. **Türkiye Odaklı:** Verilerin büyük kısmı Türkiye ve EMEA bölgesinden
3. **Teknoloji Ağırlıklı:** Software Engineer, Developer, Business Analyst gibi teknoloji pozisyonları baskın
4. **Para Birimi Karışık:** USD ve TRY beraber kullanılıyor
5. **Başvuru Yöntemleri:** 
   - OffsiteApply: %67.3 (Harici siteler)
   - ComplexOnsiteApply: %32.7 (LinkedIn üzerinden)

---

## 🎯 ANALİZ ÖNERİLERİ

### Güvenilir Analizler İçin
1. **Şirket Analizi:** Company bilgileri tam ve güvenilir
2. **Beceri Analizi:** skills/0 - skills/9 sütunları kullanılabilir
3. **Konum Analizi:** Location ve country sütunları ideal
4. **İş Türü Analizi:** workplaceTypes ve employment sütunları uygun
5. **Pozisyon Trendleri:** title ve standardizedTitle güvenilir

### Sınırlı Analizler
1. **Maaş Analizi:** Çok sınırlı veri (sadece 6 kayıt)
2. **Yan Haklar Analizi:** Veri yetersiz
3. **İşveren Değerlendirmeleri:** Mevcut değil

---

## 📋 SONUÇ

Bu ilk analiz, 14,338 iş ilanını içeren veri setinin **LinkedIn odaklı, teknoloji ağırlıklı ve Türkiye/EMEA bölgesi merkezli** bir yapıya sahip olduğunu göstermektedir. 

**Veri seti güçlü yönleri:**
- Şirket ve pozisyon bilgileri eksiksiz
- Beceri gereksinimleri detaylı
- Çalışma şekli bilgileri tam

**Gelecek analizler için öneriler:**
- Beceri trendleri analizi
- Şirket büyüklüğü vs pozisyon ilişkisi
- Uzaktan çalışma trendleri
- Coğrafi dağılım analizi

---

*Bu rapor, veri setindeki ilk 1,000 satırın detaylı analizi temel alınarak hazırlanmıştır.* 