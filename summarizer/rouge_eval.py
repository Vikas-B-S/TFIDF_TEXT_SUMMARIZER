from rouge_score import rouge_scorer
from tqdm import tqdm

def compute_rouge_scores(df, ref_col="reference_summary", gen_col="generated_summary"):

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)

    r1_f = r1_p = r1_r = 0
    r2_f = r2_p = r2_r = 0
    rl_f = rl_p = rl_r = 0

    for _, row in tqdm(df.iterrows(), total=len(df)):
        reference = row[ref_col]
        generated = row[gen_col]
        scores = scorer.score(reference, generated)

        r1_p += scores["rouge1"].precision
        r1_r += scores["rouge1"].recall
        r1_f += scores["rouge1"].fmeasure

        r2_p += scores["rouge2"].precision
        r2_r += scores["rouge2"].recall
        r2_f += scores["rouge2"].fmeasure

        rl_p += scores["rougeL"].precision
        rl_r += scores["rougeL"].recall
        rl_f += scores["rougeL"].fmeasure

    n = len(df)
    results = {
        "ROUGE-1": {"Precision": r1_p/n, "Recall": r1_r/n, "F1": r1_f/n},
        "ROUGE-2": {"Precision": r2_p/n, "Recall": r2_r/n, "F1": r2_f/n},
        "ROUGE-L": {"Precision": rl_p/n, "Recall": rl_r/n, "F1": rl_f/n}
    }
    return results
