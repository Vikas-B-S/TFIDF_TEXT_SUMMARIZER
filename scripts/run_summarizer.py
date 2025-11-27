import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from summarizer.utils import generate_summary_for_articles, save_summaries_to_csv
from summarizer.rouge_eval import compute_rouge_scores
import pandas as pd

article = [
    "This is the first article. It has multiple sentences to summarize.",
    "Here is the second article. It also contains several sentences for testing."
]

reference_summary = [
    "Short summary of first article.",
    "Summary for the second article."
]

generated_summary = generate_summary_for_articles(article, target_words=100)

save_summaries_to_csv(article, generated_summary, reference_summary, filename="data/my_summaries.csv")

df = pd.read_csv("data/my_summaries.csv")
rouge_results = compute_rouge_scores(df, ref_col="reference_summary", gen_col="generated_summary")

print("\n===== ROUGE SCORES =====")
for metric, vals in rouge_results.items():
    print(metric)
    for k, v in vals.items():
        print(f"  {k}: {v:.4f}")
