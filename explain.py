class ExplanationGenerator:
    def get_explanation(self, query, doc_text):
        query_words = set(query.lower().split())
        doc_words = set(doc_text.lower().split())

        overlap = query_words.intersection(doc_words)

        overlap_ratio = len(overlap) / max(len(query_words), 1)

        return {
            "overlap_words": list(overlap),
            "overlap_ratio": round(overlap_ratio, 3),
            "reason": "Matched because these keywords overlap between query and document."
        }
