#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
SÜTUN BAZLI KAPSAMLI ANALİZ VE TEMİZLİK SCRIPTI
Her sütunu tek tek analiz eder ve temizler.
"""

import pandas as pd
import numpy as np
import re
from collections import Counter
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class ColumnByColumnAnalyzer:
    def __init__(self, input_file="corrected_data_inconsistencies.csv"):
        self.input_file = input_file
        self.df = None
        self.analysis_results = []
        self.current_column_index = 0
        
    def load_data(self):
        """Veriyi yükle"""
        print("📂 Düzeltilmiş veri yükleniyor...")
        self.df = pd.read_csv(self.input_file, encoding='utf-8')
        print(f"✅ {len(self.df):,} satır, {len(self.df.columns)} sütun yüklendi")
        print(f"📋 Sütun listesi hazır - {len(self.df.columns)} sütun analiz edilecek")
        
    def analyze_single_column(self, column_name, save_results=True):
        """Tek bir sütunu kapsamlı analiz et"""
        if column_name not in self.df.columns:
            print(f"❌ Sütun bulunamadı: {column_name}")
            return None
            
        col = self.df[column_name]
        analysis = {
            'column_name': column_name,
            'column_index': self.current_column_index,
            'total_rows': len(col),
            'empty_analysis': {},
            'data_type_analysis': {},
            'format_analysis': {},
            'standardization_needs': {},
            'recommendations': []
        }
        
        print(f"\n{'='*80}")
        print(f"🔍 SÜTUN ANALİZİ: {column_name} (#{self.current_column_index + 1})")
        print(f"{'='*80}")
        
        # 1. BOŞ ALAN ANALİZİ
        self._analyze_empty_values(col, analysis)
        
        # 2. VERİ TİPİ ANALİZİ
        self._analyze_data_types(col, analysis)
        
        # 3. FORMAT ANALİZİ
        self._analyze_formats(col, analysis)
        
        # 4. STANDARDİZASYON İHTİYACI
        self._analyze_standardization_needs(col, analysis)
        
        # 5. ÖNERİLER
        self._generate_recommendations(col, analysis)
        
        if save_results:
            self.analysis_results.append(analysis)
        
        return analysis
    
    def _analyze_empty_values(self, col, analysis):
        """Boş değer analizi"""
        print("\n📊 1. BOŞ DEĞER ANALİZİ:")
        
        total = len(col)
        null_count = col.isnull().sum()
        empty_string_count = (col == '').sum() if col.dtype == 'object' else 0
        whitespace_count = col.astype(str).str.strip().eq('').sum() - null_count
        
        null_percent = (null_count / total) * 100
        empty_percent = (empty_string_count / total) * 100
        whitespace_percent = (whitespace_count / total) * 100
        total_empty_percent = ((null_count + empty_string_count + whitespace_count) / total) * 100
        
        analysis['empty_analysis'] = {
            'null_count': null_count,
            'empty_string_count': empty_string_count,
            'whitespace_count': whitespace_count,
            'null_percent': null_percent,
            'empty_percent': empty_percent,
            'whitespace_percent': whitespace_percent,
            'total_empty_percent': total_empty_percent,
            'filled_count': total - null_count - empty_string_count - whitespace_count
        }
        
        print(f"   🔹 Null değer: {null_count:,} (%{null_percent:.1f})")
        print(f"   🔹 Boş string: {empty_string_count:,} (%{empty_percent:.1f})")
        print(f"   🔹 Sadece boşluk: {whitespace_count:,} (%{whitespace_percent:.1f})")
        print(f"   📈 Toplam boş: {null_count + empty_string_count + whitespace_count:,} (%{total_empty_percent:.1f})")
        print(f"   ✅ Dolu veri: {total - null_count - empty_string_count - whitespace_count:,}")
        
        if total_empty_percent > 90:
            print("   🚨 UYARI: Sütunun %90'ından fazlası boş!")
        elif total_empty_percent > 50:
            print("   ⚠️ DİKKAT: Sütunun yarısından fazlası boş")
    
    def _analyze_data_types(self, col, analysis):
        """Veri tipi analizi"""
        print("\n🔢 2. VERİ TİPİ ANALİZİ:")
        
        current_dtype = str(col.dtype)
        analysis['data_type_analysis']['current_dtype'] = current_dtype
        
        print(f"   📋 Mevcut tip: {current_dtype}")
        
        # Object sütunları için detaylı analiz
        if col.dtype == 'object':
            filled_values = col.dropna()
            if len(filled_values) > 0:
                # Numeric olabilir mi?
                numeric_count = 0
                for val in filled_values.astype(str):
                    try:
                        float(val.replace(',', '.'))
                        numeric_count += 1
                    except:
                        pass
                
                numeric_percent = (numeric_count / len(filled_values)) * 100
                
                # Boolean olabilir mi?
                boolean_values = {'true', 'false', '1', '0', 'yes', 'no', 'evet', 'hayır'}
                boolean_count = sum(1 for val in filled_values.astype(str).str.lower() if val in boolean_values)
                boolean_percent = (boolean_count / len(filled_values)) * 100
                
                # Date olabilir mi?
                date_count = 0
                for val in filled_values.astype(str):
                    if re.match(r'\d{4}-\d{2}-\d{2}', val) or re.match(r'\d{2}/\d{2}/\d{4}', val):
                        date_count += 1
                date_percent = (date_count / len(filled_values)) * 100
                
                analysis['data_type_analysis'].update({
                    'numeric_convertible_percent': numeric_percent,
                    'boolean_convertible_percent': boolean_percent,
                    'date_convertible_percent': date_percent
                })
                
                print(f"   🔹 Numeric'e çevrilebilir: %{numeric_percent:.1f}")
                print(f"   🔹 Boolean'a çevrilebilir: %{boolean_percent:.1f}")
                print(f"   🔹 Date'e çevrilebilir: %{date_percent:.1f}")
                
                if numeric_percent > 80:
                    print("   💡 ÖNERİ: Numeric veri tipine çevrilebilir")
                elif boolean_percent > 80:
                    print("   💡 ÖNERİ: Boolean veri tipine çevrilebilir")
                elif date_percent > 80:
                    print("   💡 ÖNERİ: Date veri tipine çevrilebilir")
        
        # Float sütunları için integer kontrolü
        elif col.dtype in ['float64', 'float32']:
            filled_values = col.dropna()
            if len(filled_values) > 0:
                int_convertible = (filled_values == filled_values.astype(int)).all()
                analysis['data_type_analysis']['int_convertible'] = int_convertible
                
                if int_convertible:
                    print("   💡 ÖNERİ: Integer'a çevrilebilir (ondalık kısım yok)")
    
    def _analyze_formats(self, col, analysis):
        """Format analizi"""
        print("\n📝 3. FORMAT ANALİZİ:")
        
        if col.dtype == 'object':
            filled_values = col.dropna().astype(str)
            if len(filled_values) == 0:
                print("   ⚠️ Analiz edilecek değer yok")
                return
            
            # Büyük/küçük harf analizi
            uppercase_count = sum(1 for val in filled_values if val.isupper())
            lowercase_count = sum(1 for val in filled_values if val.islower())
            titlecase_count = sum(1 for val in filled_values if val.istitle())
            mixed_count = len(filled_values) - uppercase_count - lowercase_count - titlecase_count
            
            # Türkçe karakter analizi
            turkish_chars = set('çğıöşüÇĞIİÖŞÜ')
            has_turkish = sum(1 for val in filled_values if any(char in turkish_chars for char in val))
            
            # Boşluk analizi
            leading_space = sum(1 for val in filled_values if val.startswith(' '))
            trailing_space = sum(1 for val in filled_values if val.endswith(' '))
            multiple_spaces = sum(1 for val in filled_values if '  ' in val)
            
            analysis['format_analysis'] = {
                'uppercase_count': uppercase_count,
                'lowercase_count': lowercase_count,
                'titlecase_count': titlecase_count,
                'mixed_count': mixed_count,
                'has_turkish_chars': has_turkish,
                'leading_spaces': leading_space,
                'trailing_spaces': trailing_space,
                'multiple_spaces': multiple_spaces
            }
            
            print(f"   🔹 BÜYÜK HARF: {uppercase_count:,}")
            print(f"   🔹 küçük harf: {lowercase_count:,}")
            print(f"   🔹 Title Case: {titlecase_count:,}")
            print(f"   🔹 Karışık: {mixed_count:,}")
            print(f"   🔹 Türkçe karakter içeren: {has_turkish:,}")
            print(f"   🔹 Başında boşluk: {leading_space:,}")
            print(f"   🔹 Sonunda boşluk: {trailing_space:,}")
            print(f"   🔹 Çoklu boşluk: {multiple_spaces:,}")
            
            if leading_space > 0 or trailing_space > 0:
                print("   💡 ÖNERİ: Başındaki/sonundaki boşlukları temizle")
            if multiple_spaces > 0:
                print("   💡 ÖNERİ: Çoklu boşlukları tek boşluğa çevir")
                
            # En yaygın format belirleme
            format_suggestions = []
            if uppercase_count > max(lowercase_count, titlecase_count, mixed_count):
                format_suggestions.append("BÜYÜK HARF standardı")
            elif titlecase_count > max(lowercase_count, uppercase_count, mixed_count):
                format_suggestions.append("Title Case standardı")
            elif lowercase_count > max(uppercase_count, titlecase_count, mixed_count):
                format_suggestions.append("küçük harf standardı")
            
            if format_suggestions:
                print(f"   💡 ÖNERİ: {format_suggestions[0]} uygula")
    
    def _analyze_standardization_needs(self, col, analysis):
        """Standardizasyon ihtiyacı analizi"""
        print("\n🔧 4. STANDARDİZASYON İHTİYACI:")
        
        if col.dtype == 'object':
            filled_values = col.dropna().astype(str)
            if len(filled_values) == 0:
                return
            
            # Benzer değerleri bul (case-insensitive)
            value_groups = {}
            for val in filled_values:
                normalized = val.lower().strip()
                if normalized not in value_groups:
                    value_groups[normalized] = []
                value_groups[normalized].append(val)
            
            # Birden fazla varyasyonu olan değerleri bul
            needs_standardization = {k: v for k, v in value_groups.items() if len(set(v)) > 1}
            
            analysis['standardization_needs'] = {
                'total_unique_values': len(set(filled_values)),
                'needs_standardization_count': len(needs_standardization),
                'standardization_examples': {}
            }
            
            print(f"   📊 Toplam benzersiz değer: {len(set(filled_values)):,}")
            print(f"   🔧 Standardizasyon gereken: {len(needs_standardization):,}")
            
            if needs_standardization:
                print("   📝 Standardizasyon örnekleri:")
                count = 0
                for normalized, variants in needs_standardization.items():
                    if count < 5:  # İlk 5 örneği göster
                        analysis['standardization_needs']['standardization_examples'][normalized] = list(set(variants))
                        print(f"      • '{normalized}' → {list(set(variants))}")
                        count += 1
                
                if len(needs_standardization) > 5:
                    print(f"      ... ve {len(needs_standardization) - 5} tane daha")
        
        # Numeric sütunlar için format kontrolü
        elif col.dtype in ['float64', 'int64']:
            filled_values = col.dropna()
            if len(filled_values) > 0:
                # Outlier analizi
                Q1 = filled_values.quantile(0.25)
                Q3 = filled_values.quantile(0.75)
                IQR = Q3 - Q1
                outliers = filled_values[(filled_values < Q1 - 1.5*IQR) | (filled_values > Q3 + 1.5*IQR)]
                
                analysis['standardization_needs']['outlier_count'] = len(outliers)
                analysis['standardization_needs']['outlier_percent'] = (len(outliers) / len(filled_values)) * 100
                
                print(f"   📊 Aykırı değer: {len(outliers):,} (%{(len(outliers) / len(filled_values)) * 100:.1f})")
                
                if len(outliers) > 0:
                    print(f"   🔍 Aykırı değer örnekleri: {list(outliers.head(3).values)}")
    
    def _generate_recommendations(self, col, analysis):
        """Sütun için öneriler oluştur"""
        print("\n💡 5. ÖNERİLER:")
        
        recommendations = []
        
        # Boş değer önerileri
        empty_percent = analysis['empty_analysis']['total_empty_percent']
        if empty_percent > 90:
            recommendations.append("SILINMESI_ONERILIR: Sütunun %90+ boş")
        elif empty_percent > 50:
            recommendations.append("DOLDURMA_GEREKLI: Boş değerleri doldur")
        
        # Veri tipi önerileri
        if 'numeric_convertible_percent' in analysis['data_type_analysis']:
            if analysis['data_type_analysis']['numeric_convertible_percent'] > 80:
                recommendations.append("NUMERIC_DONUSUM: Sayısal veri tipine çevir")
        
        if analysis['data_type_analysis'].get('int_convertible', False):
            recommendations.append("INTEGER_DONUSUM: Float'tan Integer'a çevir")
        
        # Format önerileri
        if 'leading_spaces' in analysis['format_analysis']:
            if analysis['format_analysis']['leading_spaces'] > 0:
                recommendations.append("BOSLUKLARI_TEMIZLE: Başındaki/sonundaki boşlukları temizle")
        
        # Standardizasyon önerileri
        if 'needs_standardization_count' in analysis['standardization_needs']:
            if analysis['standardization_needs']['needs_standardization_count'] > 0:
                recommendations.append("STANDARDIZASYON: Benzer değerleri birleştir")
        
        analysis['recommendations'] = recommendations
        
        for i, rec in enumerate(recommendations, 1):
            print(f"   {i}. {rec}")
        
        if not recommendations:
            print("   ✅ Sütun temiz görünüyor!")
    
    def start_first_column_analysis(self):
        """İlk sütun analizi"""
        if self.df is None:
            self.load_data()
        
        if len(self.df.columns) == 0:
            print("❌ Analiz edilecek sütun yok!")
            return
        
        first_column = self.df.columns[0]
        self.current_column_index = 0
        
        print(f"🚀 İLK SÜTUN ANALİZİ BAŞLIYOR!")
        print(f"📋 Toplam {len(self.df.columns)} sütun var")
        print(f"🎯 İlk sütun: {first_column}")
        
        return self.analyze_single_column(first_column)

def main():
    """Ana fonksiyon"""
    analyzer = ColumnByColumnAnalyzer()
    analyzer.start_first_column_analysis()

if __name__ == "__main__":
    main() 