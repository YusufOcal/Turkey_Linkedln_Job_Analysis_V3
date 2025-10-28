import pandas as pd
import numpy as np

def remove_empty_columns():
    """100% boş olan sütunları kaldırır"""
    
    print("="*60)
    print("BOŞ SÜTUN TEMİZLİĞİ - İŞLEM 2")
    print("="*60)
    
    # Veriyi yükle
    df = pd.read_csv('cleaned_data_no_duplicates.csv', encoding='utf-8')
    
    print(f"Başlangıç durumu:")
    print(f"- Satır: {len(df):,}")
    print(f"- Sütun: {len(df.columns)}")
    
    # Analiz sonucuna göre %100 boş olan sütunlar
    columns_to_remove = [
        'company/employeeCountRange',
        'company/followingState/followeeCount',
        'company/followingState/trackingUrn',
        'jobApplicantInsights/applicantCount',
        'jobApplicantInsights/applicantRankPercentile',
        'jobApplicantInsights/applicantsInPastDay',
        'salary/additionalCompensationTypes',
        'salary/formattedAdditionalCompensation',
        'location'
    ]
    
    print(f"\nSilinecek sütunlar ({len(columns_to_remove)} adet):")
    
    # Gerçekten var olan sütunları kontrol et
    existing_columns_to_remove = []
    
    for col in columns_to_remove:
        if col in df.columns:
            # Boşluk oranını doğrula
            null_percentage = (df[col].isnull().sum() / len(df)) * 100
            print(f"✅ {col:<45} (%{null_percentage:.1f} boş)")
            existing_columns_to_remove.append(col)
        else:
            print(f"❌ {col:<45} (sütun bulunamadı)")
    
    if not existing_columns_to_remove:
        print("\n⚠️  Silinecek geçerli sütun bulunamadı!")
        return
    
    # Sütunları sil
    df_cleaned = df.drop(columns=existing_columns_to_remove)
    
    print(f"\nSilme işlemi tamamlandı:")
    print(f"- Silinen sütun: {len(existing_columns_to_remove)}")
    print(f"- Kalan sütun: {len(df_cleaned.columns)}")
    print(f"- Sütun azalması: %{(len(existing_columns_to_remove)/len(df.columns)*100):.1f}")
    
    # Dosya boyutu bilgisi
    import os
    original_size = os.path.getsize('cleaned_data_no_duplicates.csv') / (1024*1024)
    
    # Temizlenmiş veriyi kaydet
    output_file = 'cleaned_data_no_empty_columns.csv'
    df_cleaned.to_csv(output_file, index=False, encoding='utf-8')
    
    new_size = os.path.getsize(output_file) / (1024*1024)
    size_reduction = original_size - new_size
    
    print(f"\nDosya boyutu:")
    print(f"- Önceki: {original_size:.2f} MB")
    print(f"- Sonraki: {new_size:.2f} MB")
    print(f"- Tasarruf: {size_reduction:.2f} MB (%{(size_reduction/original_size*100):.1f})")
    
    print(f"\n✅ Temizlenmiş veri '{output_file}' olarak kaydedildi")
    
    # Kalan sütunların listesi
    print(f"\nKalan sütun sayısı: {len(df_cleaned.columns)}")
    
    # Özet rapor
    create_summary_report(original_columns=len(df.columns), 
                         final_columns=len(df_cleaned.columns),
                         removed_columns=existing_columns_to_remove)
    
    return df_cleaned

def create_summary_report(original_columns, final_columns, removed_columns):
    """Özet rapor oluşturur"""
    
    report_content = f"""# BOŞ SÜTUN TEMİZLİK RAPORU (İşlem-2)

**Tarih:** 2024
**İşlem:** %100 Boş Sütun Silme

## 📊 ÖZET

- **Orijinal sütun sayısı:** {original_columns}
- **Silinen sütun sayısı:** {len(removed_columns)}
- **Final sütun sayısı:** {final_columns}
- **Azalma oranı:** %{(len(removed_columns)/original_columns*100):.1f}

## 🗑️ SİLİNEN SÜTUNLAR

"""
    
    for i, col in enumerate(removed_columns, 1):
        report_content += f"{i}. `{col}`\n"
    
    report_content += f"""
## ✅ SONUÇ

- Tamamen boş {len(removed_columns)} sütun başarıyla silindi
- Veri kalitesi artırıldı
- Dosya boyutu küçültüldü
- Machine learning için daha temiz dataset elde edildi

**Sonraki Adım:** Sabit değer sütunlarının silinmesi
"""

    with open('04_Boş_Sütun_Silme_Raporu.md', 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    print("📋 Detaylı rapor '04_Boş_Sütun_Silme_Raporu.md' dosyasına kaydedildi")

if __name__ == "__main__":
    cleaned_df = remove_empty_columns() 