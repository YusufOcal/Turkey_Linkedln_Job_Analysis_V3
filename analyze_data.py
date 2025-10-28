import csv
import sys

def analyze_csv():
    filename = 'merged_all_data.csv'
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            
            # İlk satırı (başlıkları) oku
            headers = next(csv_reader)
            print(f"Sütun sayısı: {len(headers)}")
            print(f"Sütun isimleri: {headers}")
            print()
            
            # İlk 5 veri satırını oku
            print("İlk 5 veri satırı:")
            for i, row in enumerate(csv_reader):
                if i >= 5:
                    break
                print(f"Satır {i+1}: {row[:5]}...")  # İlk 5 kolonu göster
            
            # Dosya sonuna git ve toplam satır sayısını bul
            file.seek(0)
            total_rows = sum(1 for row in csv_reader) - 1  # Header hariç
            print(f"\nToplam veri satırı: {total_rows}")
            
    except Exception as e:
        print(f"Hata: {e}")

if __name__ == "__main__":
    analyze_csv() 