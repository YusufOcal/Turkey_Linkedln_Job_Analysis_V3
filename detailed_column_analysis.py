import csv
import re
from collections import Counter

def analyze_column_details():
    filename = 'merged_all_data.csv'
    
    print("="*80)
    print("DETAYLI SÜTUN ANALİZ RAPORU")
    print("="*80)
    
    try:
        # İlk okuma: Başlıkları ve genel bilgileri al
        with open(filename, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            headers = next(csv_reader)
            
            # Tüm veriyi oku (bellek sınırlaması için ilk 1000 satır)
            all_rows = []
            for i, row in enumerate(csv_reader):
                if i >= 1000:  # İlk 1000 satırı analiz et
                    break
                all_rows.append(row)
        
        total_analyzed_rows = len(all_rows)
        print(f"Analiz edilen satır sayısı: {total_analyzed_rows}")
        print(f"Toplam sütun sayısı: {len(headers)}")
        print()
        
        # Her sütun için detaylı analiz
        for col_idx, header in enumerate(headers):
            print(f"SÜTUN {col_idx + 1}: {header}")
            print("-" * 60)
            
            # Bu sütundaki tüm değerleri topla
            column_values = []
            for row in all_rows:
                if col_idx < len(row):
                    value = row[col_idx].strip()
                    column_values.append(value)
                else:
                    column_values.append('')
            
            # Boş değerler
            empty_count = column_values.count('')
            non_empty_values = [v for v in column_values if v != '']
            
            print(f"Boş değer sayısı: {empty_count}/{total_analyzed_rows} ({(empty_count/total_analyzed_rows)*100:.1f}%)")
            print(f"Dolu değer sayısı: {len(non_empty_values)}")
            
            if non_empty_values:
                # Benzersiz değer sayısı
                unique_values = list(set(non_empty_values))
                print(f"Benzersiz değer sayısı: {len(unique_values)}")
                
                # Veri tipi analizi
                data_types = analyze_data_type(non_empty_values[:100])  # İlk 100 değeri kontrol et
                print(f"Veri tipi: {data_types}")
                
                # En sık görülen değerler
                value_counts = Counter(non_empty_values)
                most_common = value_counts.most_common(5)
                print("En sık görülen değerler:")
                for value, count in most_common:
                    if len(str(value)) > 50:
                        display_value = str(value)[:50] + "..."
                    else:
                        display_value = str(value)
                    print(f"  '{display_value}' -> {count} kez")
                
                # Örnek değerler
                sample_values = non_empty_values[:3]
                print("Örnek değerler:")
                for i, value in enumerate(sample_values, 1):
                    if len(str(value)) > 100:
                        display_value = str(value)[:100] + "..."
                    else:
                        display_value = str(value)
                    print(f"  {i}. {display_value}")
                
                # Sütun anlamı tahmin etme
                column_meaning = predict_column_meaning(header, non_empty_values[:50])
                print(f"Sütun anlamı: {column_meaning}")
            
            print()
            print("="*80)
            print()
    
    except Exception as e:
        print(f"Hata oluştu: {e}")

def analyze_data_type(values):
    """Değerlerin veri tipini analiz et"""
    if not values:
        return "Boş"
    
    # Sayı kontrolü
    numeric_count = 0
    boolean_count = 0
    url_count = 0
    date_count = 0
    
    for value in values:
        str_value = str(value).strip()
        
        # Boolean kontrolü
        if str_value.lower() in ['true', 'false']:
            boolean_count += 1
        # Sayı kontrolü (int veya float)
        elif re.match(r'^-?\d+\.?\d*$', str_value):
            numeric_count += 1
        # URL kontrolü
        elif re.match(r'https?://', str_value):
            url_count += 1
        # Tarih kontrolü (basit)
        elif re.match(r'\d{4}-\d{2}-\d{2}', str_value):
            date_count += 1
    
    total = len(values)
    if boolean_count > total * 0.8:
        return "Boolean"
    elif numeric_count > total * 0.8:
        return "Sayısal"
    elif url_count > total * 0.5:
        return "URL"
    elif date_count > total * 0.5:
        return "Tarih"
    else:
        return "Metin"

def predict_column_meaning(header, sample_values):
    """Sütun başlığı ve örnek değerlere bakarak sütunun anlamını tahmin et"""
    header_lower = header.lower()
    
    # Sütun adı analizi
    if 'company' in header_lower:
        if 'name' in header_lower:
            return "Şirket Adı"
        elif 'website' in header_lower:
            return "Şirket Web Sitesi"
        elif 'description' in header_lower:
            return "Şirket Açıklaması"
        elif 'address' in header_lower:
            return "Şirket Adresi"
        elif 'logo' in header_lower:
            return "Şirket Logosu"
        elif 'employee' in header_lower:
            return "Çalışan Sayısı Bilgisi"
        else:
            return "Şirket İle İlgili Bilgi"
    
    elif 'job' in header_lower:
        if 'function' in header_lower:
            return "İş Fonksiyonu"
        elif 'state' in header_lower:
            return "İş Durumu"
        elif 'workplace' in header_lower:
            return "Çalışma Şekli (Ofis/Uzaktan)"
        else:
            return "İş İle İlgili Bilgi"
    
    elif 'salary' in header_lower:
        return "Maaş Bilgisi"
    
    elif 'location' in header_lower:
        return "Konum Bilgisi"
    
    elif 'skill' in header_lower:
        return "Gerekli Beceri"
    
    elif 'apply' in header_lower:
        if 'url' in header_lower:
            return "Başvuru URL'si"
        elif 'method' in header_lower:
            return "Başvuru Yöntemi"
        else:
            return "Başvuru Bilgisi"
    
    elif 'title' in header_lower:
        return "İş Pozisyon Başlığı"
    
    elif 'description' in header_lower:
        return "Açıklama Metni"
    
    elif 'recruiter' in header_lower:
        return "İşe Alım Uzmanı Bilgisi"
    
    elif header_lower in ['id']:
        return "Benzersiz Kimlik"
    
    elif header_lower in ['views']:
        return "Görüntülenme Sayısı"
    
    elif 'posted' in header_lower:
        return "Yayınlanma Tarihi/Zamanı"
    
    elif 'benefits' in header_lower:
        return "Yan Haklar"
    
    elif 'country' in header_lower:
        return "Ülke Bilgisi"
    
    elif 'industry' in header_lower:
        return "Sektör Bilgisi"
    
    elif 'employment' in header_lower:
        return "İstihdam Türü"
    
    elif 'experience' in header_lower:
        return "Deneyim Seviyesi"
    
    elif 'remote' in header_lower:
        return "Uzaktan Çalışma İmkanı"
    
    else:
        # Örnek değerlere bakarak tahmin et
        if sample_values:
            first_value = str(sample_values[0]).lower()
            if 'http' in first_value:
                return "URL/Link"
            elif first_value in ['true', 'false']:
                return "Evet/Hayır (Boolean)"
        
        return "Bilinmeyen/Diğer"

if __name__ == "__main__":
    analyze_column_details() 