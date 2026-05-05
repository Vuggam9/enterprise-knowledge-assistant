from typing import List

import faiss

from app.embed import get_embedding


class RAGSystem:
    def __init__(self) -> None:
        self.index = None
        self.chunks: List[str] = []

    def build_index(self, chunks: List[str]) -> int:
        if not chunks:
            raise ValueError("No chunks provided to build index.")

        embeddings = get_embedding(chunks)
        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatIP(dimension)
        self.index.add(embeddings)
        self.chunks = chunks
        return len(chunks)

    def search(self, query: str, k: int = 3) -> List[str]:
        if self.index is None or not self.chunks:
            raise ValueError("Index has not been built yet. Upload a file first.")

        query_embedding = get_embedding([query])
        top_k = min(k, len(self.chunks))
        _, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            if idx == -1:
                continue
            results.append(self.chunks[idx])
        return results
