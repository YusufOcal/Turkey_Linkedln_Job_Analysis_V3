import pandas as pd
import numpy as np

def analyze_constant_columns():
    """Sabit değer sütunlarını analiz ederek mantıksız olanları tespit eder"""
    
    print("="*70)
    print("SABİT DEĞER SÜTUNLARI MANTIK ANALİZİ")
    print("="*70)
    
    # Veriyi yükle
    df = pd.read_csv('cleaned_data_no_empty_columns.csv', encoding='utf-8')
    
    # Sabit değer sütunları ve beklenen mantık
    constant_columns_analysis = {
        'applyingInfo/closed': {
            'expected_logic': 'NORMAL - Sadece aktif işler toplanmış olabilir',
            'suspicious': False
        },
        'company/companyAddress/type': {
            'expected_logic': 'NORMAL - Address type genelde "place" olur',
            'suspicious': False
        },
        'company/followingState/following': {
            'expected_logic': 'NORMAL - Kullanıcı hiç şirket takip etmemiş olabilir',
            'suspicious': False
        },
        'company/followingState/followingType': {
            'expected_logic': 'NORMAL - Default tip normal',
            'suspicious': False
        },
        'jobApplicantInsights/applicantThresholdMet': {
            'expected_logic': 'ŞÜPHELİ - Bazı işler için threshold met olması beklenir',
            'suspicious': True
        },
        'jobState': {
            'expected_logic': 'NORMAL - Sadece listelenmiş işler toplanmış',
            'suspicious': False
        },
        'location/countryISOCode': {
            'expected_logic': 'KONTROL EDİLMELİ - Türkiye + international işler var mıydı?',
            'suspicious': True
        },
        'recruiter/isPremium': {
            'expected_logic': 'ŞÜPHELİ - LinkedIn\'de premium recruiters olması beklenir',
            'suspicious': True
        },
        'salary/compensationSource': {
            'expected_logic': 'NORMAL - Tek kaynak mantıklı',
            'suspicious': False
        },
        'salaryInsights/compensationBreakdown/0/compensationType': {
            'expected_logic': 'NORMAL - Sadece base salary tipi mantıklı',
            'suspicious': False
        },
        'salaryInsights/jobCompensationAvailable': {
            'expected_logic': 'ŞÜPHELİ - %99.4 salary bilgisi yok ama hep True diyor',
            'suspicious': True
        },
        'salaryInsights/lockModuleShown': {
            'expected_logic': 'NORMAL - Lock module gösterilmemiş',
            'suspicious': False
        },
        'salaryInsights/providedByEmployer': {
            'expected_logic': 'ŞÜPHELİ - %99.4 salary bilgisi yok ama hep True diyor',
            'suspicious': True
        },
        'salaryInsights/rightRailEligible': {
            'expected_logic': 'NORMAL - Right rail gösterilmiyor',
            'suspicious': False
        },
        'salaryInsights/salaryExplorerUrl': {
            'expected_logic': 'NORMAL - Standart URL mantıklı',
            'suspicious': False
        }
    }
    
    print("SÜTUN BAZLI MANTIK ANALİZİ:")
    print("="*70)
    
    normal_columns = []
    suspicious_columns = []
    missing_columns = []
    
    for col, analysis in constant_columns_analysis.items():
        if col in df.columns:
            # Gerçek değerleri kontrol et
            unique_values = df[col].dropna().unique()
            unique_count = len(unique_values)
            
            print(f"\n📊 {col}")
            print(f"   Benzersiz değer sayısı: {unique_count}")
            if unique_count <= 5:
                print(f"   Değerler: {list(unique_values)}")
            print(f"   Mantık: {analysis['expected_logic']}")
            
            if analysis['suspicious']:
                suspicious_columns.append(col)
                print(f"   🚨 DURUMu: ŞÜPHELİ")
            else:
                normal_columns.append(col)
                print(f"   ✅ DURUM: NORMAL")
        else:
            missing_columns.append(col)
            print(f"❌ {col} - Sütun bulunamadı")
    
    # Özel analizler
    print(f"\n" + "="*70)
    print("ÖZEL KONTROLLER")
    print("="*70)
    
    # Country code kontrolü
    analyze_country_distribution(df)
    
    # Salary insights tutarsızlığı
    analyze_salary_inconsistency(df)
    
    # Recruiter premium oranı
    analyze_recruiter_data(df)
    
    # Sonuç önerileri
    print(f"\n" + "="*70)
    print("SONUÇ VE ÖNERİLER")
    print("="*70)
    
    print(f"✅ Normal sütunlar ({len(normal_columns)} adet):")
    for col in normal_columns:
        print(f"   • {col}")
    
    print(f"\n🚨 Şüpheli sütunlar ({len(suspicious_columns)} adet):")
    for col in suspicious_columns:
        print(f"   • {col}")
    
    # Öneri matrisi
    create_recommendation_matrix(normal_columns, suspicious_columns)

def analyze_country_distribution(df):
    """Ülke dağılımını kontrol eder"""
    
    print("\n🌍 ÜLKE DAĞILIMI KONTROLÜ:")
    
    # country sütunu kontrol
    if 'country' in df.columns:
        country_dist = df['country'].value_counts()
        print(f"   Country sütunu: {dict(country_dist)}")
    
    # location/countryISOCode kontrol
    if 'location/countryISOCode' in df.columns:
        iso_dist = df['location/countryISOCode'].value_counts()
        null_count = df['location/countryISOCode'].isnull().sum()
        print(f"   ISO Code: {dict(iso_dist)} + {null_count} null")
    
    # formattedLocation'da international işler var mı?
    if 'formattedLocation' in df.columns:
        locations = df['formattedLocation'].dropna()
        tr_jobs = sum(1 for loc in locations if 'türkiye' in loc.lower() or 'turkey' in loc.lower())
        total_jobs = len(locations)
        international_jobs = total_jobs - tr_jobs
        print(f"   Lokasyon dağılımı: {tr_jobs} TR + {international_jobs} uluslararası")
        
        if international_jobs > 0:
            print("   🚨 SONUÇ: Uluslararası işler var ama ISO code hep TR!")

def analyze_salary_inconsistency(df):
    """Maaş bilgisi tutarsızlığını kontrol eder"""
    
    print("\n💰 MAAŞ BİLGİSİ TUTARSIZLIK KONTROLÜ:")
    
    # Gerçek salary bilgisi olanlar
    salary_info_cols = ['salary/formattedBaseSalary', 'salaryInsights/compensationBreakdown/0/maxSalary']
    
    has_real_salary = 0
    for col in salary_info_cols:
        if col in df.columns:
            non_null = df[col].dropna()
            has_real_salary += len(non_null)
    
    print(f"   Gerçek maaş bilgisi olan kayıt: {has_real_salary}")
    
    # jobCompensationAvailable kontrolü
    if 'salaryInsights/jobCompensationAvailable' in df.columns:
        available_count = df['salaryInsights/jobCompensationAvailable'].sum()
        print(f"   jobCompensationAvailable=True: {available_count}")
        
        if available_count == len(df) and has_real_salary < len(df) * 0.1:
            print("   🚨 SONUÇ: Hep 'available' diyor ama çoğunluğunda maaş bilgisi yok!")

def analyze_recruiter_data(df):
    """Recruiter verilerini kontrol eder"""
    
    print("\n👤 RECRUITER VERİSİ KONTROLÜ:")
    
    # Recruiter bilgisi olan kayıtlar
    recruiter_cols = ['recruiter/name', 'recruiter/headline', 'recruiter/profileUrl']
    
    has_recruiter_info = 0
    for col in recruiter_cols:
        if col in df.columns:
            non_null = df[col].dropna()
            has_recruiter_info = max(has_recruiter_info, len(non_null))
    
    print(f"   Recruiter bilgisi olan kayıt: {has_recruiter_info}")
    
    # isPremium kontrolü
    if 'recruiter/isPremium' in df.columns:
        premium_dist = df['recruiter/isPremium'].value_counts()
        print(f"   isPremium dağılımı: {dict(premium_dist)}")
        
        if has_recruiter_info > 1000:  # Çok fazla recruiter varsa
            all_false = df['recruiter/isPremium'].dropna().eq(False).all()
            if all_false:
                print("   🚨 SONUÇ: Bu kadar recruiter varken hiçbiri premium değil - şüpheli!")

def create_recommendation_matrix(normal_columns, suspicious_columns):
    """Öneri matrisi oluşturur"""
    
    print(f"\n📋 ÖNERI MATRİSİ:")
    print("─" * 50)
    
    if suspicious_columns:
        print("🚨 ŞÜPHELİ SÜTUNLAR İÇİN AKSİYONLAR:")
        
        action_map = {
            'jobApplicantInsights/applicantThresholdMet': 'SİL - Hep False, insight yok',
            'location/countryISOCode': 'SİL - Yanlış veri, international işler var',
            'recruiter/isPremium': 'SİL - Hep False, gerçekçi değil',
            'salaryInsights/jobCompensationAvailable': 'SİL - Yanıltıcı, çoğunlukta salary yok',
            'salaryInsights/providedByEmployer': 'SİL - Yanıltıcı, çoğunlukta salary yok'
        }
        
        for col in suspicious_columns:
            action = action_map.get(col, 'KONTROL ET - Manuel inceleme gerekli')
            print(f"   • {col}")
            print(f"     Aksiyon: {action}")
    
    print(f"\n✅ NORMAL SÜTUNLAR:")
    print("   Bu sütunlar insight verebilir, saklanmalı")
    
    if normal_columns:
        insight_map = {
            'applyingInfo/closed': 'İş ilanı durumu insight\'ı',
            'jobState': 'İş listesi durumu',
            'salary/compensationSource': 'Maaş kaynağı standardizasyonu',
            'salaryInsights/lockModuleShown': 'UI/UX insight\'ı'
        }
        
        for col in normal_columns:
            insight = insight_map.get(col, 'Genel veri kalitesi için faydalı')
            print(f"   • {col}: {insight}")

if __name__ == "__main__":
    analyze_constant_columns() 