
## Arabic-Root-Clustering/
│
├── data.txt             # (1) ملف النص الخام
├── preprocessing.py     # (2) ملف مخصص فقط لأدوات التنظيف
├── analyzer.py          # (3) الكلاس الذكي (Smart ISRI)
├── main.py              # (4) ملف التشغيل الرئيسي الذي يربط الجميع
└── README.md            # ملف الوصف للـ GitHub


# Arabic Root Clustering & Analyzer 🧠

A specialized NLP tool designed to analyze Arabic text, handling both **Modern Standard Arabic (MSA)** and **Dialects (Slang)**. It uses a hybrid approach to map words to their linguistic roots and clusters semantically related words together.

## 🚀 Features (المميزات)
* **Modular Design:** Clean code architecture separating preprocessing, logic, and execution.
* **Dialect Handling:** Includes a mapping layer to translate common Arabic slang (e.g., "شلون", "بدنا") to MSA before processing.
* **Root Clustering:** Instead of just stemming, it groups words belonging to the same root family (e.g., `[كتب] -> {كتب, مكتبة, كاتب}`).
* **JSON Export:** Automatically saves analysis results for external use.

## 📂 Project Structure
* `main.py`: The entry point script to run the analysis.
* `analyzer.py`: Contains the `ArabicRootAnalyzer` class (Inherits from NLTK ISRI).
* `preprocessing.py`: Helper module for text normalization and cleaning.
* `data.txt`: Input text file containing Arabic text.

## 🛠️ Installation & Requirements
You need Python 3.x and the `nltk` library.

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Arabic-Root-Analyzer.git](https://github.com/YOUR_USERNAME/Arabic-Root-Analyzer.git)