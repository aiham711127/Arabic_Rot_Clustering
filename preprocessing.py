
import re

def normalize_text(text):
    """
    دالة شاملة لتوحيد النصوص العربية وتنظيفها
    """
    # 1. توحيد الألفات (أ، إ، آ -> ا)
    text = re.sub(r"[إأآ]", "ا", text)
    
    # 2. توحيد الياء والتاء المربوطة (اختياري حسب الحاجة، هنا سنكتفي بالألف)
    # text = re.sub(r"ى", "ي", text)
    
    # 3. إزالة التشكيل (Diaritics)
    text = re.sub(r'[\u064B-\u065F]', '', text)
    
    # 4. إزالة الرموز وعلامات الترقيم والأرقام
    text = re.sub(r'[^\w\s]', '', text)
    text = re.sub(r'\d+', '', text)
    
    return text.strip()
