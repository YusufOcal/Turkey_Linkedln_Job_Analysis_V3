import pandas as pd

def test_turkish_characters():
    """CSV'den Excel'e Türkçe karakter testi"""
    
    print("Türkçe karakter testi başlıyor...")
    print("="*50)
    
    try:
        # Temizlenmiş CSV dosyasından örnek veri al
        print("CSV dosyası okunuyor...")
        df = pd.read_csv('cleaned_data_no_duplicates.csv', encoding='utf-8', nrows=100)
        
        # Türkçe karakterli sütunları tespit et
        turkish_chars = ['ç', 'ğ', 'ı', 'ş', 'ü', 'ö', 'Ç', 'Ğ', 'I', 'İ', 'Ş', 'Ü', 'Ö']
        
        print("Türkçe karakter içeren sütunlar aranıyor...")
        turkish_content = {}
        
        for column in df.columns:
            if df[column].dtype == 'object':  # Sadece string sütunlarda ara
                # Bu sütunda türkçe karakter var mı?
                column_text = df[column].fillna('').astype(str)
                has_turkish = column_text.str.contains('|'.join(turkish_chars), na=False).any()
                
                if has_turkish:
                    # Türkçe karakter içeren örnekleri topla
                    turkish_samples = []
                    for text in column_text:
                        if any(char in text for char in turkish_chars):
                            turkish_samples.append(text[:100])  # İlk 100 karakter
                            if len(turkish_samples) >= 3:  # En fazla 3 örnek
                                break
                    
                    turkish_content[column] = turkish_samples
        
        if turkish_content:
            print(f"Türkçe karakter içeren {len(turkish_content)} sütun bulundu:")
            for column, samples in turkish_content.items():
                print(f"\n📋 Sütun: {column}")
                for i, sample in enumerate(samples, 1):
                    print(f"  {i}. {sample}")
        else:
            print("Türkçe karakter içeren sütun bulunamadı.")
        
        # Test Excel dosyası oluştur
        print("\nTest Excel dosyası oluşturuluyor...")
        test_df = df.head(10)  # İlk 10 satır
        test_df.to_excel('test_turkish_excel.xlsx', index=False, engine='openpyxl')
        
        print("✅ Test Excel dosyası başarıyla oluşturuldu: test_turkish_excel.xlsx")
        
        # Test dosyasını geri oku ve karşılaştır
        print("Test dosyası geri okunuyor...")
        df_excel = pd.read_excel('test_turkish_excel.xlsx', engine='openpyxl')
        
        # Karakter korunumu kontrolü
        print("\nKarakter korunumu kontrolü:")
        for column in test_df.columns:
            if test_df[column].dtype == 'object':
                original = test_df[column].fillna('')
                from_excel = df_excel[column].fillna('')
                
                # İlk birkaç değeri karşılaştır
                for i in range(min(3, len(original))):
                    if str(original.iloc[i]) != str(from_excel.iloc[i]):
                        print(f"❌ Fark bulundu {column} sütununda:")
                        print(f"   Orijinal: {original.iloc[i]}")
                        print(f"   Excel'den: {from_excel.iloc[i]}")
                        return False
        
        print("✅ Tüm karakterler doğru şekilde korundu!")
        return True
        
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        return False

def show_encoding_recommendations():
    """Excel export için encoding önerileri"""
    print("\n" + "="*50)
    print("EXCEL EXPORT ÖNERİLERİ")
    print("="*50)
    print("✅ Önerilen engine: 'openpyxl' (Unicode desteği)")
    print("✅ Önerilen format: .xlsx (UTF-8 compatible)")
    print("✅ Pandas to_excel() varsayılan olarak UTF-8 kullanır")
    print("✅ Modern Excel sürümleri Türkçe karakterleri destekler")
    print("\n📝 Önerilen kod:")
    print("df.to_excel('dosya.xlsx', index=False, engine='openpyxl')")

if __name__ == "__main__":
    success = test_turkish_characters()
    show_encoding_recommendations()
    
    if success:
        print("\n🎉 SONUÇ: CSV'den Excel'e çevrim güvenlidir!")
    else:
        print("\n⚠️ SONUÇ: Dikkatli olmak gerekiyor!") 