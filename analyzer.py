
from collections import defaultdict
from nltk.stem.isri import ISRIStemmer
import preprocessing  # استدعاء الملف السابق (الربط)

class ArabicRootAnalyzer(ISRIStemmer):
    def __init__(self):
        super().__init__()
        self.root_clusters = defaultdict(set)
        # قاموس اللهجات مدمج هنا
        self.dialect_map = {
            "إحنا": "نحن", "بدنا": "نريد", "عشان": "لأجل",
            "ينبسط": "يسعد", "شلون": "كيف", "بدهم": "يريدون",
            "مسكرة": "مغلقة", "نشوف": "نرى", "الزلمة": "الرجل",
            "مبارح": "أمس"
        }

    def _get_smart_root(self, word):
        # 1. تنظيف الكلمة باستخدام دالة الملف الخارجي
        clean_word = preprocessing.normalize_text(word)
        
        # 2. ترجمة العامية
        msa_word = self.dialect_map.get(clean_word, clean_word)
        
        # 3. تجاهل الكلمات القصيرة جداً (حروف الجر)
        if len(msa_word) < 3:
            return None
            
        # 4. استخراج الجذر باستخدام ISRI
        return super().stem(msa_word)

    def analyze_file_content(self, text):
        self.root_clusters.clear()
        tokens = text.split()
        
        for token in tokens:
            root = self._get_smart_root(token)
            if root:
                self.root_clusters[root].add(token)
        
        return self.root_clusters