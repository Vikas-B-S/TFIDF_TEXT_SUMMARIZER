import pandas as pd
from .extractive import fast_extractive_summary

def generate_summary_for_articles(article_list, target_words=100):

    summaries = [fast_extractive_summary(text, target_words) for text in article_list]
    return summaries

def save_summaries_to_csv(articles, summaries, references=None, filename="summaries.csv"):

    data = {"text": articles, "generated_summary": summaries}
    if references:
        data["reference_summary"] = references
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"Saved summaries to {filename}")
