import json
from analyzer import ArabicRootAnalyzer # استدعاء الكلاس من ملفه

def load_data(filepath):
    """قراءة الملف النصي بأمان"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print("❌ خطأ: لم يتم العثور على ملف البيانات data.txt")
        return ""

def main():
    # 1. تجهيز البيانات
    input_text = load_data("data.txt")
    if not input_text: return

    print("📄 تم تحميل النص بنجاح. جاري التحليل...\n")

    # 2. إنشاء الكائن
    analyzer = ArabicRootAnalyzer()
    
    # 3. التشغيل
    results = analyzer.analyze_file_content(input_text)
    
    # 4. عرض التقرير
    print(f"📊 النتائج: تم استخراج {len(results)} عائلات جذرية.\n")
    
    # ترتيب النتائج حسب الأكثر تكراراً
    sorted_roots = sorted(results.items(), key=lambda x: len(x[1]), reverse=True)
    
    for root, words in sorted_roots:
        print(f"🔹 الجذر [{root}]: {list(words)}")

    # 5. حفظ النتائج JSON
    with open("results.json", "w", encoding='utf-8') as f:
        # نحول الـ set إلى list عشان الـ JSON
        json_ready = {k: list(v) for k, v in results.items()}
        json.dump(json_ready, f, ensure_ascii=False, indent=4)
        print("\n✅ تم حفظ النتائج في ملف results.json")

if __name__ == "__main__":
    main()
