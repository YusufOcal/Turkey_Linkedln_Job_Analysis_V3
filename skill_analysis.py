import pandas as pd
import numpy as np
from collections import Counter, defaultdict
import re

def analyze_skills_data():
    """Skills sütunlarını detaylı analiz eder"""
    
    df = pd.read_csv('cleaned_data_no_duplicates.csv', encoding='utf-8')
    
    print("="*80)
    print("BECERİ ANALİZİ RAPORU")
    print("="*80)
    
    # Skills sütunlarını topla
    skill_columns = [col for col in df.columns if col.startswith('skills/')]
    print(f"Toplam skill sütunu: {len(skill_columns)}")
    
    # Tüm becerileri topla
    all_skills = []
    skill_counts_per_job = []
    
    for index, row in df.iterrows():
        job_skills = []
        for col in skill_columns:
            skill = row[col]
            if pd.notna(skill) and str(skill).strip():
                all_skills.append(str(skill).strip())
                job_skills.append(str(skill).strip())
        skill_counts_per_job.append(len(job_skills))
    
    print(f"Toplam beceri kaydı: {len(all_skills):,}")
    print(f"Ortalama iş başına beceri: {np.mean(skill_counts_per_job):.1f}")
    print(f"Maksimum beceri sayısı: {max(skill_counts_per_job)}")
    print(f"Hiç beceri olmayan iş: {skill_counts_per_job.count(0):,}")
    print()
    
    # En sık beceriler
    skill_counter = Counter(all_skills)
    print("="*50)
    print("EN SIK BECERİLER (Top 30)")
    print("="*50)
    
    for i, (skill, count) in enumerate(skill_counter.most_common(30), 1):
        percentage = (count / len(df)) * 100
        print(f"{i:2d}. {skill:<30} {count:>5} ({percentage:>5.1f}%)")
    
    # Beceri kategorileri analizi
    print("\n" + "="*50)
    print("BECERİ KATEGORİ ANALİZİ")
    print("="*50)
    
    tech_skills = identify_tech_skills(skill_counter)
    soft_skills = identify_soft_skills(skill_counter)
    language_skills = identify_language_skills(skill_counter)
    
    print(f"Teknik beceriler: {len(tech_skills)} ({sum(tech_skills.values())} kayıt)")
    print(f"Yumuşak beceriler: {len(soft_skills)} ({sum(soft_skills.values())} kayıt)")
    print(f"Dil becerileri: {len(language_skills)} ({sum(language_skills.values())} kayıt)")
    
    # Skill co-occurrence analizi
    analyze_skill_cooccurrence(df, skill_columns)
    
    # Job title - skill relation
    analyze_job_skill_relation(df, skill_columns)
    
    return {
        'total_skills': len(all_skills),
        'unique_skills': len(skill_counter),
        'most_common': skill_counter.most_common(20),
        'tech_skills': tech_skills,
        'soft_skills': soft_skills,
        'language_skills': language_skills
    }

def identify_tech_skills(skill_counter):
    """Teknik becerileri tespit eder"""
    
    tech_keywords = [
        'python', 'java', 'javascript', 'react', 'sql', 'mysql', 'postgresql',
        'mongodb', 'docker', 'kubernetes', 'aws', 'azure', 'git', 'github',
        'html', 'css', 'node', 'angular', 'vue', 'tensorflow', 'pytorch',
        'machine learning', 'data science', 'artificial intelligence',
        'api', 'rest', 'json', 'xml', 'linux', 'windows', 'unix',
        'devops', 'ci/cd', 'jenkins', 'agile', 'scrum', 'jira',
        'programming', 'software development', 'web development',
        'mobile development', 'android', 'ios', 'swift', 'kotlin'
    ]
    
    tech_skills = {}
    for skill, count in skill_counter.items():
        skill_lower = skill.lower()
        if any(keyword in skill_lower for keyword in tech_keywords):
            tech_skills[skill] = count
    
    return tech_skills

def identify_soft_skills(skill_counter):
    """Yumuşak becerileri tespit eder"""
    
    soft_keywords = [
        'communication', 'leadership', 'teamwork', 'problem solving',
        'analytical', 'creative', 'time management', 'project management',
        'presentation', 'negotiation', 'customer service', 'sales',
        'marketing', 'strategic', 'planning', 'organization',
        'adaptability', 'flexibility', 'collaboration', 'mentoring',
        'iletişim', 'liderlik', 'takım', 'analitik', 'yaratıcı',
        'proje yönetimi', 'sunum', 'müzakere', 'satış', 'pazarlama'
    ]
    
    soft_skills = {}
    for skill, count in skill_counter.items():
        skill_lower = skill.lower()
        if any(keyword in skill_lower for keyword in soft_keywords):
            soft_skills[skill] = count
    
    return soft_skills

def identify_language_skills(skill_counter):
    """Dil becerilerini tespit eder"""
    
    language_keywords = [
        'english', 'turkish', 'german', 'french', 'spanish', 'russian',
        'arabic', 'chinese', 'japanese', 'korean', 'italian',
        'ingilizce', 'türkçe', 'almanca', 'fransızca', 'ispanyolca',
        'rusça', 'arapça', 'çince', 'japonca', 'korece', 'italyanca'
    ]
    
    language_skills = {}
    for skill, count in skill_counter.items():
        skill_lower = skill.lower()
        if any(keyword in skill_lower for keyword in language_keywords):
            language_skills[skill] = count
    
    return language_skills

def analyze_skill_cooccurrence(df, skill_columns):
    """Birlikte kullanılan becerileri analiz eder"""
    
    print("\n" + "="*50)
    print("BECERİ BİRLİKTE KULLANIM ANALİZİ")
    print("="*50)
    
    cooccurrence = defaultdict(int)
    
    for index, row in df.iterrows():
        job_skills = []
        for col in skill_columns:
            skill = row[col]
            if pd.notna(skill) and str(skill).strip():
                job_skills.append(str(skill).strip())
        
        # Her beceri çifti için sayım
        for i in range(len(job_skills)):
            for j in range(i+1, len(job_skills)):
                skill1, skill2 = sorted([job_skills[i], job_skills[j]])
                cooccurrence[(skill1, skill2)] += 1
    
    # En çok birlikte kullanılan beceri çiftleri
    print("En çok birlikte kullanılan beceri çiftleri:")
    for i, ((skill1, skill2), count) in enumerate(
        sorted(cooccurrence.items(), key=lambda x: x[1], reverse=True)[:15], 1
    ):
        print(f"{i:2d}. {skill1} + {skill2}: {count} iş")

def analyze_job_skill_relation(df, skill_columns):
    """İş unvanları ve beceriler arasındaki ilişkiyi analiz eder"""
    
    print("\n" + "="*50)
    print("İŞ UNVANI - BECERİ İLİŞKİSİ ANALİZİ")
    print("="*50)
    
    # Standardized title'lar için skill analizi
    job_skills = defaultdict(list)
    
    for index, row in df.iterrows():
        title = row.get('standardizedTitle', '')
        if pd.isna(title):
            continue
            
        title = str(title).strip()
        job_skill_list = []
        
        for col in skill_columns:
            skill = row[col]
            if pd.notna(skill) and str(skill).strip():
                job_skill_list.append(str(skill).strip())
        
        if job_skill_list:
            job_skills[title].extend(job_skill_list)
    
    # En popüler job title'lar için skill analizi
    title_counts = {title: len(skills) for title, skills in job_skills.items()}
    top_titles = sorted(title_counts.items(), key=lambda x: x[1], reverse=True)[:10]
    
    print("En popüler iş unvanları ve en sık becerileri:")
    for title, total_skills in top_titles:
        skill_counter = Counter(job_skills[title])
        top_skills = skill_counter.most_common(5)
        print(f"\n{title} ({total_skills} toplam beceri):")
        for skill, count in top_skills:
            print(f"  • {skill}: {count}")

if __name__ == "__main__":
    results = analyze_skills_data() 