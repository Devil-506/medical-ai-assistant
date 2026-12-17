"""French local retrieval demo using only fictional equipment documents."""
import json
import argparse
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

DOCS = json.loads(Path(__file__).with_name("corpus.json").read_text())
TEXTS = [d["title"] + ". " + d["text"] for d in DOCS]


class Search:
    def __init__(self, mode="char_wb"):
        self.encoder = TfidfVectorizer(analyzer=mode, ngram_range=(3, 5) if mode=="char_wb" else (1, 1),
                                       strip_accents="unicode", sublinear_tf=True)
        self.index = self.encoder.fit_transform(TEXTS)

    def find(self, query):
        scores = (self.index @ self.encoder.transform([query]).T).toarray().ravel()
        top, second = scores.argsort()[-2:][::-1]
        if scores[top] < .20 or scores[top] - scores[second] < .06:
            return None
        return {**DOCS[top], "similarity": round(float(scores[top]), 4)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("query")
    result = Search().find(parser.parse_args().query)
    print(json.dumps(result, ensure_ascii=False, indent=2) if result else "Aucune source suffisamment précise.")
