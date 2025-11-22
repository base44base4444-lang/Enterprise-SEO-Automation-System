# seo_automation/analyzer.py
import re
from collections import Counter
from typing import List
from .models import ProductInput

# Stopwords عربي + إنجليزي
STOP_WORDS = {
    "the", "and", "in", "of", "to", "a", "is", "for", "on", "with",
    "في", "من", "على", "عن", "مع", "هذا", "هذه", "تم", "كان", "ما", "هو", "هي"
}

def analyze_intent(product: ProductInput) -> str:
    """
    Determines buyer intent: Transactional / Informational / Navigational
    """
    text = (product.name + " " + (product.description or "")).lower()
    
    # قاعدة بسيطة للكشف عن نية البحث المعلوماتية
    informational_keywords = ["how to", "guide", "tutorial", "طريقة", "كيفية"]
    if any(word in text for word in informational_keywords):
        return "Informational"
    
    # المنتجات الإلكترونية/التجارية عادة Transactional لو السعر > 0
    if product.price and product.price > 0:
        return "Transactional"
    
    return "Navigational"

def extract_keywords(product: ProductInput, top_n: int = 5) -> List[str]:
    """
    Extracts top keywords from product name, description, and specs
    """
    text = (product.name + " " + (product.description or "")).lower()
    # إزالة الرموز الغريبة
    text = re.sub(r'[^\w\s]', '', text)
    words = text.split()
    
    filtered_words = [w for w in words if w not in STOP_WORDS and len(w) > 2]
    
    # رفع وزن كلمات الاسم
    name_words = [w for w in re.sub(r'[^\w\s]', '', product.name.lower()).split() if w not in STOP_WORDS]
    
    counter = Counter(filtered_words)
    for w in name_words:
        counter[w] += 3  # boost priority
    
    keywords = [item[0] for item in counter.most_common(top_n)]
    return keywords
