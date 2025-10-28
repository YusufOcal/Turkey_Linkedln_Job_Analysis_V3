import pandas as pd
import numpy as np
from collections import Counter
import re

def analyze_location_industry_data():
    """Lokasyon ve sektör verilerini detaylı analiz eder"""
    
    df = pd.read_csv('cleaned_data_no_duplicates.csv', encoding='utf-8')
    
    print("="*80)
    print("LOKASYON VE SEKTÖR ANALİZİ RAPORU")
    print("="*80)
    
    # Lokasyon analizi
    analyze_locations(df)
    
    # İşyeri türü analizi
    analyze_workplace_types(df)
    
    # Sektör analizi
    analyze_industries(df)
    
    # Şirket büyüklüğü analizi
    analyze_company_sizes(df)

def analyze_locations(df):
    """Lokasyon verilerini analiz eder"""
    
    print("\n" + "="*50)
    print("LOKASYON ANALİZİ")
    print("="*50)
    
    # formattedLocation analizi
    location_col = 'formattedLocation'
    if location_col in df.columns:
        locations = df[location_col].dropna()
        location_counter = Counter(locations)
        
        print(f"Toplam lokasyon kaydı: {len(locations):,}")
        print(f"Benzersiz lokasyon: {len(location_counter)}")
        print()
        
        print("En popüler lokasyonlar:")
        for i, (location, count) in enumerate(location_counter.most_common(20), 1):
            percentage = (count / len(df)) * 100
            print(f"{i:2d}. {location:<40} {count:>5} ({percentage:>5.1f}%)")
        
        # İstanbul analizi
        istanbul_variations = [loc for loc in location_counter.keys() 
                             if 'istanbul' in loc.lower() or 'İstanbul' in loc]
        istanbul_total = sum(location_counter[loc] for loc in istanbul_variations)
        
        print(f"\nİstanbul toplamı: {istanbul_total:,} iş ({(istanbul_total/len(df)*100):.1f}%)")
        print("İstanbul varyasyonları:")
        for loc in istanbul_variations:
            print(f"  • {loc}: {location_counter[loc]}")
        
        # Türkiye vs International
        tr_jobs = sum(1 for loc in locations if 'türkiye' in loc.lower() or 'turkey' in loc.lower())
        international_jobs = len(locations) - tr_jobs
        
        print(f"\nTürkiye işleri: {tr_jobs:,} ({(tr_jobs/len(df)*100):.1f}%)")
        print(f"Uluslararası işler: {international_jobs:,} ({(international_jobs/len(df)*100):.1f}%)")

def analyze_workplace_types(df):
    """İşyeri türlerini analiz eder"""
    
    print("\n" + "="*50)
    print("İŞYERİ TÜRÜ ANALİZİ")
    print("="*50)
    
    # workRemoteAllowed
    if 'workRemoteAllowed' in df.columns:
        remote_counts = df['workRemoteAllowed'].value_counts()
        print("Remote çalışma durumu:")
        for value, count in remote_counts.items():
            percentage = (count / len(df)) * 100
            print(f"  {value}: {count:,} ({percentage:.1f}%)")
    
    # workplaceTypes/0
    workplace_col = 'workplaceTypes/0'
    if workplace_col in df.columns:
        workplace_types = df[workplace_col].dropna()
        workplace_counter = Counter(workplace_types)
        
        print(f"\nİşyeri türü dağılımı:")
        for workplace_type, count in workplace_counter.most_common():
            percentage = (count / len(df)) * 100
            print(f"  {workplace_type}: {count:,} ({percentage:.1f}%)")
    
    # Lokasyon + workplace type kombinasyonu
    if 'formattedLocation' in df.columns and workplace_col in df.columns:
        print(f"\nLokasyon-İşyeri Türü Kombinasyonu:")
        location_workplace = df.groupby(['formattedLocation', workplace_col]).size().reset_index(name='count')
        top_combinations = location_workplace.nlargest(10, 'count')
        
        for _, row in top_combinations.iterrows():
            percentage = (row['count'] / len(df)) * 100
            print(f"  {row['formattedLocation']} + {row[workplace_col]}: {row['count']} ({percentage:.1f}%)")

def analyze_industries(df):
    """Sektör verilerini analiz eder"""
    
    print("\n" + "="*50)
    print("SEKTÖR ANALİZİ")
    print("="*50)
    
    # formattedIndustries sütunları
    industry_columns = [col for col in df.columns if col.startswith('formattedIndustries/')]
    
    if industry_columns:
        all_industries = []
        
        for col in industry_columns:
            industries = df[col].dropna()
            all_industries.extend(industries.tolist())
        
        industry_counter = Counter(all_industries)
        
        print(f"Toplam sektör kaydı: {len(all_industries):,}")
        print(f"Benzersiz sektör: {len(industry_counter)}")
        print()
        
        print("En popüler sektörler:")
        for i, (industry, count) in enumerate(industry_counter.most_common(20), 1):
            percentage = (count / len(df)) * 100
            print(f"{i:2d}. {industry:<50} {count:>5} ({percentage:>5.1f}%)")
        
        # Teknoloji sektörü analizi
        tech_keywords = ['software', 'technology', 'it services', 'computer', 'internet', 
                        'telecommunications', 'fintech', 'yazılım', 'teknoloji', 'bilgisayar']
        
        tech_industries = [industry for industry in industry_counter.keys() 
                          if any(keyword in industry.lower() for keyword in tech_keywords)]
        
        tech_total = sum(industry_counter[industry] for industry in tech_industries)
        print(f"\nTeknoloji sektörü toplamı: {tech_total:,} ({(tech_total/len(df)*100):.1f}%)")
        print("Teknoloji alt sektörleri:")
        for industry in tech_industries:
            if industry_counter[industry] > 10:  # En az 10 iş olan sektörler
                print(f"  • {industry}: {industry_counter[industry]}")

def analyze_company_sizes(df):
    """Şirket büyüklüğü verilerini analiz eder"""
    
    print("\n" + "="*50)
    print("ŞİRKET BÜYÜKLÜĞÜ ANALİZİ")
    print("="*50)
    
    # company/employeeCount analizi
    employee_col = 'company/employeeCount'
    if employee_col in df.columns:
        employee_counts = df[employee_col].dropna()
        
        print(f"Çalışan sayısı bilgisi olan şirket: {len(employee_counts):,}")
        print(f"Ortalama çalışan sayısı: {employee_counts.mean():.0f}")
        print(f"Medyan çalışan sayısı: {employee_counts.median():.0f}")
        print(f"Maksimum çalışan sayısı: {employee_counts.max():,.0f}")
        print()
        
        # Şirket büyüklüğü kategorileri
        def categorize_company_size(count):
            if pd.isna(count):
                return 'Bilinmiyor'
            elif count < 50:
                return 'Startup (<50)'
            elif count < 200:
                return 'Küçük (50-200)'
            elif count < 1000:
                return 'Orta (200-1000)'
            elif count < 5000:
                return 'Büyük (1000-5000)'
            else:
                return 'Kurumsal (5000+)'
        
        df_temp = df.copy()
        df_temp['company_size_category'] = df_temp[employee_col].apply(categorize_company_size)
        size_distribution = df_temp['company_size_category'].value_counts()
        
        print("Şirket büyüklüğü dağılımı:")
        for category, count in size_distribution.items():
            percentage = (count / len(df)) * 100
            print(f"  {category:<20}: {count:>5,} ({percentage:>5.1f}%)")
    
    # employeeCountRange analizi
    range_start_col = 'company/employeeCountRange/start'
    range_end_col = 'company/employeeCountRange/end'
    
    if range_start_col in df.columns and range_end_col in df.columns:
        range_data = df[[range_start_col, range_end_col]].dropna()
        
        if len(range_data) > 0:
            print(f"\nÇalışan aralığı bilgisi olan şirket: {len(range_data):,}")
            
            # En yaygın aralıklar
            range_combinations = range_data.apply(
                lambda row: f"{int(row[range_start_col])}-{int(row[range_end_col])}", 
                axis=1
            )
            range_counter = Counter(range_combinations)
            
            print("En yaygın çalışan aralıkları:")
            for range_str, count in range_counter.most_common(10):
                percentage = (count / len(df)) * 100
                print(f"  {range_str:<15}: {count:>5} ({percentage:>5.1f}%)")
    
    # Şirket ismi analizi
    company_name_col = 'companyName'
    if company_name_col in df.columns:
        company_names = df[company_name_col].dropna()
        company_counter = Counter(company_names)
        
        print(f"\nToplam şirket: {len(company_counter):,}")
        print("En çok ilan veren şirketler:")
        for i, (company, count) in enumerate(company_counter.most_common(15), 1):
            percentage = (count / len(df)) * 100
            print(f"{i:2d}. {company:<40} {count:>3} ilan ({percentage:>4.1f}%)")

if __name__ == "__main__":
    analyze_location_industry_data() 