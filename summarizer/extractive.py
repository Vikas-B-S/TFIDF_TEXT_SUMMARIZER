from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from .preprocessing import clean_and_split_sentences

def fast_extractive_summary(text, target_words=100):

    sentences = clean_and_split_sentences(text)
    if not sentences:
        return ""

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(sentences)

    sim_matrix = cosine_similarity(tfidf_matrix)
    scores = sim_matrix.sum(axis=1)

    ranked_idx = np.argsort(scores)[::-1]

    summary_sentences = []
    current_words = 0
    for idx in ranked_idx:
        sent = sentences[idx]
        summary_sentences.append(sent)
        current_words += len(sent.split())
        if current_words >= target_words:
            break

    summary_sentences_sorted = sorted(summary_sentences, key=lambda x: sentences.index(x))
    return " ".join(summary_sentences_sorted)
