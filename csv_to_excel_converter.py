import pandas as pd
import os

def convert_csv_to_excel():
    """Temizlenmiş CSV dosyasını Excel formatına çevirir"""
    
    input_file = 'cleaned_data_no_duplicates.csv'
    output_file = 'cleaned_data_no_duplicates.xlsx'
    
    print("CSV'den Excel'e çevrim işlemi başlıyor...")
    print("="*60)
    
    try:
        # CSV dosyasını oku
        print("CSV dosyası okunuyor...")
        df = pd.read_csv(input_file, encoding='utf-8')
        
        # Başlangıç bilgileri
        print(f"Okunan satır sayısı: {len(df):,}")
        print(f"Okunan sütun sayısı: {len(df.columns)}")
        
        # Excel'e kaydet
        print("Excel dosyasına yazılıyor...")
        df.to_excel(output_file, index=False, engine='openpyxl')
        
        # Başarı bilgileri
        print(f"✅ Excel dosyası başarıyla oluşturuldu: {output_file}")
        
        # Dosya boyutu karşılaştırması
        csv_size = os.path.getsize(input_file) / (1024*1024)  # MB
        excel_size = os.path.getsize(output_file) / (1024*1024)  # MB
        
        print(f"CSV dosya boyutu: {csv_size:.2f} MB")
        print(f"Excel dosya boyutu: {excel_size:.2f} MB")
        print(f"Boyut farkı: {excel_size - csv_size:.2f} MB")
        
        # Veri doğrulaması
        print("\nVeri bütünlüğü kontrolü...")
        df_excel = pd.read_excel(output_file, engine='openpyxl')
        
        if len(df) == len(df_excel) and len(df.columns) == len(df_excel.columns):
            print("✅ Veri bütünlüğü korundu!")
        else:
            print("❌ Veri bütünlüğü sorunu!")
            print(f"CSV: {len(df)} satır, {len(df.columns)} sütun")
            print(f"Excel: {len(df_excel)} satır, {len(df_excel.columns)} sütun")
        
        print("="*60)
        print("Çevrim işlemi tamamlandı.")
        
        return True
        
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")
        return False

def show_file_info():
    """Oluşturulan dosyalar hakkında bilgi verir"""
    
    files = ['cleaned_data_no_duplicates.csv', 'cleaned_data_no_duplicates.xlsx']
    
    print("\n" + "="*60)
    print("DOSYA BİLGİLERİ")
    print("="*60)
    
    for file in files:
        if os.path.exists(file):
            size = os.path.getsize(file) / (1024*1024)  # MB
            print(f"📁 {file}")
            print(f"   Boyut: {size:.2f} MB")
            
            # DataFrame info
            if file.endswith('.csv'):
                df = pd.read_csv(file, encoding='utf-8')
            else:
                df = pd.read_excel(file, engine='openpyxl')
            
            print(f"   Satır: {len(df):,}")
            print(f"   Sütun: {len(df.columns)}")
            print()

if __name__ == "__main__":
    success = convert_csv_to_excel()
    
    if success:
        show_file_info()
        print("🎉 CSV dosyası başarıyla Excel formatına çevrildi!")
        print("📊 Artık her iki format da mevcut:")
        print("   • cleaned_data_no_duplicates.csv")
        print("   • cleaned_data_no_duplicates.xlsx")
    else:
        print("❌ Çevrim işlemi başarısız oldu.") 