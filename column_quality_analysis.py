import pandas as pd
import numpy as np
import re
from collections import Counter

def analyze_column_quality():
    """Her sütunu tek tek analiz ederek veri kalitesi sorunlarını tespit eder"""
    
    df = pd.read_csv('cleaned_data_no_duplicates.csv', encoding='utf-8')
    
    print("="*80)
    print("SÜTUN KALİTESİ DETAYLI ANALİZ RAPORU")
    print("="*80)
    print(f"Toplam satır: {len(df):,}")
    print(f"Toplam sütun: {len(df.columns)}")
    print()
    
    quality_issues = {}
    
    for i, column in enumerate(df.columns, 1):
        print(f"SÜTUN {i}/124: {column}")
        print("-" * 70)
        
        issues = analyze_single_column(df, column)
        if issues:
            quality_issues[column] = issues
        
        print()
    
    # Özet rapor
    print("="*80)
    print("SORUN ÖZETİ")
    print("="*80)
    
    if quality_issues:
        for column, issues in quality_issues.items():
            print(f"🔴 {column}:")
            for issue in issues:
                print(f"   • {issue}")
        print(f"\nToplam sorunlu sütun: {len(quality_issues)}")
    else:
        print("✅ Hiçbir sütunda kritik sorun bulunamadı!")

def analyze_single_column(df, column):
    """Tek bir sütunu detaylı analiz eder"""
    
    issues = []
    col_data = df[column]
    
    # 1. BOŞ ALAN YOĞUNLUĞU
    null_count = col_data.isnull().sum()
    null_percentage = (null_count / len(df)) * 100
    
    print(f"Boş değer: {null_count:,} ({null_percentage:.1f}%)")
    
    if null_percentage > 80:
        issues.append(f"Çok yüksek boş oran: %{null_percentage:.1f}")
    elif null_percentage > 50:
        issues.append(f"Yüksek boş oran: %{null_percentage:.1f}")
    
    # Non-null değerler üzerinde çalış
    non_null_data = col_data.dropna()
    
    if len(non_null_data) == 0:
        issues.append("Sütun tamamen boş!")
        return issues
    
    # 2. VERİ TİPİ UYUMLULUĞU
    current_dtype = str(col_data.dtype)
    print(f"Mevcut tip: {current_dtype}")
    
    # String sütunlar için detaylı analiz
    if current_dtype == 'object':
        string_analysis = analyze_string_column(non_null_data, column)
        issues.extend(string_analysis)
    
    # Sayısal sütunlar için analiz
    elif 'int' in current_dtype or 'float' in current_dtype:
        numeric_analysis = analyze_numeric_column(non_null_data, column)
        issues.extend(numeric_analysis)
    
    # 3. BENZERSIZ DEĞER SAYISI
    unique_count = non_null_data.nunique()
    unique_percentage = (unique_count / len(non_null_data)) * 100
    
    print(f"Benzersiz değer: {unique_count:,} ({unique_percentage:.1f}%)")
    
    if unique_count == 1:
        issues.append("Sabit değer - sütun silinebilir")
    elif unique_percentage < 1 and len(non_null_data) > 1000:
        issues.append(f"Çok az benzersiz değer: %{unique_percentage:.1f}")
    
    # 4. EN SIK DEĞERLER
    if unique_count <= 20:
        value_counts = non_null_data.value_counts().head(5)
        print("En sık değerler:")
        for value, count in value_counts.items():
            display_value = str(value)[:50] + "..." if len(str(value)) > 50 else str(value)
            print(f"  '{display_value}': {count}")
    
    return issues

def analyze_string_column(data, column_name):
    """String sütunları detaylı analiz eder"""
    
    issues = []
    
    # String'e çevir
    str_data = data.astype(str)
    
    # 1. BÜYÜK/KÜÇÜK HARF PROBLEMLERİ
    case_issues = detect_case_issues(str_data)
    if case_issues:
        issues.append(f"Büyük/küçük harf sorunları: {case_issues} grup")
    
    # 2. TÜRKÇE KARAKTER TUTARSIZLIKLARI
    turkish_issues = detect_turkish_char_issues(str_data)
    if turkish_issues:
        issues.append(f"Türkçe karakter tutarsızlıkları: {turkish_issues}")
    
    # 3. FAZLA BOSLUK SORUNLARI
    whitespace_issues = detect_whitespace_issues(str_data)
    if whitespace_issues:
        issues.append(f"Boşluk sorunları: {whitespace_issues}%")
    
    # 4. URL FORMATI KONTROL
    if 'url' in column_name.lower() or 'link' in column_name.lower():
        url_issues = detect_url_issues(str_data)
        if url_issues:
            issues.append(f"URL format sorunları: {url_issues}")
    
    # 5. SAYISAL GÖRÜNÜMLÜ STRING'LER
    numeric_strings = detect_numeric_strings(str_data)
    if numeric_strings > 50:  # %50'den fazlası sayısal görünüyorsa
        issues.append(f"Sayısal string olabilir: %{numeric_strings:.1f}")
    
    return issues

def analyze_numeric_column(data, column_name):
    """Sayısal sütunları analiz eder"""
    
    issues = []
    
    # 1. AYKIRI DEĞERLER (IQR yöntemi)
    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)
    IQR = Q3 - Q1
    
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = data[(data < lower_bound) | (data > upper_bound)]
    outlier_percentage = (len(outliers) / len(data)) * 100
    
    print(f"Aykırı değer: {len(outliers)} ({outlier_percentage:.1f}%)")
    
    if outlier_percentage > 10:
        issues.append(f"Çok fazla aykırı değer: %{outlier_percentage:.1f}")
    
    # 2. NEGATİF DEĞER KONTROLÜ
    if (data < 0).any():
        negative_count = (data < 0).sum()
        negative_percentage = (negative_count / len(data)) * 100
        issues.append(f"Negatif değerler: {negative_count} (%{negative_percentage:.1f})")
    
    # 3. SIFIR DEĞER YOĞUNLUĞU
    zero_count = (data == 0).sum()
    zero_percentage = (zero_count / len(data)) * 100
    
    if zero_percentage > 30:
        issues.append(f"Çok fazla sıfır: %{zero_percentage:.1f}")
    
    # 4. DECIMAL SAYILAR VS INT
    if data.dtype == 'float64':
        is_all_integers = data.apply(lambda x: x.is_integer() if pd.notnull(x) else True).all()
        if is_all_integers:
            issues.append("Float ama tüm değerler tam sayı - int'e çevrilebilir")
    
    return issues

def detect_case_issues(str_data):
    """Büyük/küçük harf sorunlarını tespit eder"""
    
    # Sadece alfabetik karakterli değerleri al
    alpha_data = str_data[str_data.str.contains(r'^[a-zA-ZçğıöşüÇĞIİÖŞÜ\s]+$', na=False)]
    
    if len(alpha_data) == 0:
        return 0
    
    # Normalizasyon sonrası benzersiz değer sayısını karşılaştır
    original_unique = alpha_data.nunique()
    normalized_unique = alpha_data.str.lower().nunique()
    
    if original_unique > normalized_unique:
        return original_unique - normalized_unique
    
    return 0

def detect_turkish_char_issues(str_data):
    """Türkçe karakter tutarsızlıklarını tespit eder"""
    
    # i/ı, I/İ karışıklıkları
    issues = []
    
    # 'i' ve 'ı' karışıklığı
    has_i = str_data.str.contains('i', na=False).any()
    has_dotless_i = str_data.str.contains('ı', na=False).any()
    
    if has_i and has_dotless_i:
        # Benzer kelimeler var mı kontrol et
        sample_with_i = str_data[str_data.str.contains('i', na=False)].iloc[0] if has_i else ""
        sample_with_dotless = str_data[str_data.str.contains('ı', na=False)].iloc[0] if has_dotless_i else ""
        
        if sample_with_i.lower().replace('i', 'ı') == sample_with_dotless.lower():
            issues.append("i/ı karışıklığı")
    
    return ", ".join(issues) if issues else None

def detect_whitespace_issues(str_data):
    """Boşluk sorunlarını tespit eder"""
    
    # Baş/sonda boşluk
    needs_strip = str_data[str_data != str_data.str.strip()]
    strip_percentage = (len(needs_strip) / len(str_data)) * 100
    
    if strip_percentage > 5:
        return strip_percentage
    
    return None

def detect_url_issues(str_data):
    """URL format sorunlarını tespit eder"""
    
    # HTTP/HTTPS ile başlamayanlar
    valid_urls = str_data.str.match(r'^https?://', na=False)
    invalid_percentage = ((~valid_urls).sum() / len(str_data)) * 100
    
    if invalid_percentage > 5:
        return f"%{invalid_percentage:.1f} geçersiz URL"
    
    return None

def detect_numeric_strings(str_data):
    """Sayısal görünümlü string'leri tespit eder"""
    
    # Sadece sayı/nokta/virgül içeren değerler
    numeric_pattern = str_data.str.match(r'^[\d\.,\-\+\s]+$', na=False)
    numeric_percentage = (numeric_pattern.sum() / len(str_data)) * 100
    
    return numeric_percentage

if __name__ == "__main__":
    analyze_column_quality() 