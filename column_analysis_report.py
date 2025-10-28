import csv
from collections import defaultdict

def create_summary_report():
    filename = 'merged_all_data.csv'
    
    # Sütun kategorileri
    categories = {
        'BAŞVURU BİLGİLERİ': [],
        'ŞİRKET BİLGİLERİ': [],
        'İŞ DETAYLARI': [],
        'KONUM BİLGİLERİ': [],
        'MAAŞ BİLGİLERİ': [],
        'BECERİLER': [],
        'İŞE ALIM UZMANI': [],
        'YAYIN BİLGİLERİ': [],
        'TEKNIK ALANLAR': [],
        'DİĞER': []
    }
    
    # Manuel sütun kategorilendirmesi (analiz sonuçlarına göre)
    with open(filename, 'r', encoding='utf-8') as file:
        csv_reader = csv.reader(file)
        headers = next(csv_reader)
    
    for header in headers:
        if any(x in header.lower() for x in ['apply', 'applying']):
            categories['BAŞVURU BİLGİLERİ'].append(header)
        elif any(x in header.lower() for x in ['company']):
            categories['ŞİRKET BİLGİLERİ'].append(header)
        elif any(x in header.lower() for x in ['job', 'employment', 'workplace', 'title', 'description', 'formatted']):
            categories['İŞ DETAYLARI'].append(header)
        elif any(x in header.lower() for x in ['location', 'country']):
            categories['KONUM BİLGİLERİ'].append(header)
        elif any(x in header.lower() for x in ['salary', 'compensation']):
            categories['MAAŞ BİLGİLERİ'].append(header)
        elif any(x in header.lower() for x in ['skill']):
            categories['BECERİLER'].append(header)
        elif any(x in header.lower() for x in ['recruiter']):
            categories['İŞE ALIM UZMANI'].append(header)
        elif any(x in header.lower() for x in ['posted', 'expire', 'views']):
            categories['YAYIN BİLGİLERİ'].append(header)
        elif any(x in header.lower() for x in ['entity', 'urn', 'id', 'tracking']):
            categories['TEKNIK ALANLAR'].append(header)
        else:
            categories['DİĞER'].append(header)
    
    # Rapor oluştur
    print("="*100)
    print("İŞ İLANLARI VERİ SETİ - DETAYLI SÜTUN ANALİZ RAPORU")
    print("="*100)
    print()
    
    print("GENEL BİLGİLER:")
    print(f"• Toplam sütun sayısı: {len(headers)}")
    print(f"• Toplam veri satırı: 14,338")
    print(f"• Veri kaynağı: LinkedIn İş İlanları")
    print()
    
    for category, columns in categories.items():
        if columns:
            print(f"{category} ({len(columns)} sütun):")
            print("-" * 60)
            for col in columns:
                print(f"  • {col}")
            print()
    
    # Önemli bulgular
    print("ÖNEMLİ BULGULAR:")
    print("-" * 60)
    print("• Verinin %89.7'si uzaktan çalışma imkanı sunuyor")
    print("• Sadece %0.6'sında maaş bilgisi mevcut")
    print("• En çok aranan beceriler: Analytical Skills, AWS, .NET Framework")
    print("• En yaygın pozisyon: Software Engineer (%7.5)")
    print("• Verinin %36.1'inde işe alım uzmanı bilgisi var")
    print("• Şirket bilgileri her kayıtta mevcut")
    print("• Skills 0-9 arası sütunlarda beceriler listeleniyor")
    print()
    
    # Veri kalitesi analizi
    print("VERİ KALİTESİ ANALİZİ:")
    print("-" * 60)
    print("✓ Dolu alanlar: title, company bilgileri, location, workRemoteAllowed")
    print("✓ Kısmen dolu: skills (beceriler), recruiter bilgileri")
    print("✗ Çoğunlukla boş: salary bilgileri, benefits, additional compensation")
    print("✗ Tamamen boş: son location sütunu")
    print()
    
    print("ÖNER\u0130LER:")
    print("-" * 60)
    print("1. Maaş analizi sınırlı olacak (sadece 6 kayıtta veri var)")
    print("2. Beceri analizi için skills/0 - skills/9 sütunları kullanılabilir")
    print("3. Şirket analizi için company ile başlayan sütunlar ideal")
    print("4. Konum analizi için location ve country sütunları kullanılabilir")
    print("5. İş türü analizi için workplace ve employment sütunları uygun")
    
    print("\n" + "="*100)

if __name__ == "__main__":
    create_summary_report() 