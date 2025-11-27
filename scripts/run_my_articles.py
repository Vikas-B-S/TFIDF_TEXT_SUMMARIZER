
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pandas as pd
from summarizer.utils import generate_summary_for_articles, save_summaries_to_csv
from summarizer.rouge_eval import compute_rouge_scores
import os

csv_path = "data/my_articles.csv"  
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"{csv_path} not found! Please create it with 'text' column.")

df = pd.read_csv(csv_path)
if "article" not in df.columns:
    raise ValueError("CSV must have a 'article' column with articles.")

articles = df['article'].tolist()
references = df['reference_summary'].tolist() if 'reference_summary' in df.columns else None

print("Generating summaries...")
summaries = generate_summary_for_articles(articles, target_words=100)

output_csv = "data/my_summaries.csv"
save_summaries_to_csv(articles, summaries, references, filename=output_csv)

if references:
    print("Computing ROUGE scores...")
    df_results = pd.read_csv(output_csv)
    rouge_results = compute_rouge_scores(df_results, ref_col="reference_summary", gen_col="generated_summary")

    print("\n===== ROUGE SCORES =====")
    for metric, vals in rouge_results.items():
        print(metric)
        for k, v in vals.items():
            print(f"  {k}: {v:.4f}")
else:
    print("No 'reference' column found in CSV. Skipping ROUGE evaluation.")
