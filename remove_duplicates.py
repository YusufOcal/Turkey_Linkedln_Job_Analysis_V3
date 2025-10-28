import pandas as pd
import os

def remove_duplicates():
    input_file = 'merged_all_data.csv'
    output_file = 'cleaned_data_no_duplicates.csv'
    
    print("Duplike satır temizleme işlemi başlatılıyor...")
    print("="*60)
    
    try:
        # CSV dosyasını oku
        print("CSV dosyası okunuyor...")
        df = pd.read_csv(input_file, encoding='utf-8')
        
        # Başlangıç durumu
        initial_count = len(df)
        print(f"Başlangıç satır sayısı: {initial_count:,}")
        
        # Duplike satırları tespit et
        print("Duplike satırlar tespit ediliyor...")
        duplicates = df.duplicated()
        duplicate_count = duplicates.sum()
        
        print(f"Tespit edilen duplike satır sayısı: {duplicate_count:,}")
        
        if duplicate_count > 0:
            # Duplike satırları kaldır
            print("Duplike satırlar kaldırılıyor...")
            df_cleaned = df.drop_duplicates()
            
            # Temizlenmiş veri istatistikleri
            final_count = len(df_cleaned)
            removed_count = initial_count - final_count
            
            print(f"Kaldırılan satır sayısı: {removed_count:,}")
            print(f"Kalan satır sayısı: {final_count:,}")
            print(f"Kaldırma oranı: %{(removed_count/initial_count)*100:.2f}")
            
            # Temizlenmiş veriyi kaydet
            print(f"Temizlenmiş veri '{output_file}' dosyasına kaydediliyor...")
            df_cleaned.to_csv(output_file, index=False, encoding='utf-8')
            
            # Dosya boyutu karşılaştırması
            original_size = os.path.getsize(input_file) / (1024*1024)  # MB
            cleaned_size = os.path.getsize(output_file) / (1024*1024)  # MB
            
            print(f"Orijinal dosya boyutu: {original_size:.2f} MB")
            print(f"Temizlenmiş dosya boyutu: {cleaned_size:.2f} MB")
            print(f"Boyut azalması: {original_size - cleaned_size:.2f} MB")
            
        else:
            print("Duplike satır bulunamadı. Veri zaten temiz.")
            print("Yeni dosya oluşturulmadı.")
        
        print("="*60)
        print("İşlem tamamlandı.")
        
        return duplicate_count
        
    except Exception as e:
        print(f"Hata oluştu: {e}")
        return None

def analyze_duplicates():
    """Duplike satırların detaylı analizini yapar"""
    input_file = 'merged_all_data.csv'
    
    print("\nDuplike analizi yapılıyor...")
    print("-"*40)
    
    try:
        df = pd.read_csv(input_file, encoding='utf-8')
        
        # Tüm satır bazında duplikatlar
        all_duplicates = df[df.duplicated(keep=False)]
        
        if len(all_duplicates) > 0:
            print(f"Duplike olan toplam satır sayısı: {len(all_duplicates)}")
            
            # Tekrar eden satır grupları
            duplicate_groups = all_duplicates.groupby(all_duplicates.columns.tolist()).size()
            duplicate_groups = duplicate_groups[duplicate_groups > 1].sort_values(ascending=False)
            
            print(f"Farklı duplike grup sayısı: {len(duplicate_groups)}")
            print("En çok tekrar eden gruplar:")
            
            for i, (group_data, count) in enumerate(duplicate_groups.head(3).items()):
                print(f"  {i+1}. grup: {count} kez tekrar ediyor")
        else:
            print("Duplike satır bulunamadı.")
            
    except Exception as e:
        print(f"Analiz hatası: {e}")

if __name__ == "__main__":
    # Duplike satırları kaldır
    duplicate_count = remove_duplicates()
    
    # Detaylı analiz yap
    if duplicate_count is not None and duplicate_count > 0:
        analyze_duplicates() 