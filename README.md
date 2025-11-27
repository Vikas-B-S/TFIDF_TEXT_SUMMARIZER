# TF-IDF Extractive Summarization

This project implements an extractive summarization pipeline using **TF-IDF** and **cosine similarity**.  
It includes utilities for processing articles, generating summaries, and evaluating them using **ROUGE scores**.

---

## 📁 Project Structure

```
tfidf_summarization/
│── data/
│   ├── my_articles.csv        # Input articles
│   ├── my_summaries.csv       # Auto-generated summaries
│
│── summarizer/
│   ├── extractor.py           # TF-IDF sentence ranking logic
│   ├── preprocessing.py       # Text cleaning and sentence splitting
│   ├── rouge_eval.py          # ROUGE score evaluation
│   ├── utils.py               # Summary generation + CSV saving
│
│── scripts/
│   ├── run_my_articles.py     # Run summarization on CSV file
│   ├── run_summarizer.py      # Example summarization + ROUGE evaluation
│
│── README.md
│── requirements.txt
```

---

## 🚀 Features

- Extractive summarization using **TF-IDF** similarity scoring  
- Sentence ranking using **cosine similarity**  
- Automatic summary generation for CSV datasets  
- **ROUGE-1**, **ROUGE-2**, and **ROUGE-L** evaluation  
- Clean and modular project structure  

---

## 📝 How to Use

### **1️⃣ Add your articles**

Place your CSV file inside the `data/` folder.

**Required column:**
- `article` — text of the article  

**Optional:**
- `reference_summary` — for ROUGE evaluation  

---

### **2️⃣ Run summarizer on your dataset**

Run:

```
python scripts/run_my_articles.py
```

This will:

- Read your CSV  
- Generate summaries  
- Save results to `data/my_summaries.csv`  
- Compute ROUGE scores (if reference summaries exist)  

---

### ⭐ Run summarizer on sample articles

```
python scripts/run_summarizer.py
```

---

## 🔧 Requirements

Install dependencies:

```
pip install -r requirements.txt
```

**Main packages:**

- scikit-learn  
- pandas  
- rouge-score  
- numpy  
- tqdm  

