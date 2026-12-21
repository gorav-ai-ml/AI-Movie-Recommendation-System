import pandas as pd
from collections import Counter
from math import sqrt


class MovieRecommender:
    def __init__(self):
        self.movies = pd.read_csv("tmdb_5000_movies.csv")

        self.movies = self.movies.dropna(
            subset=["title", "overview"]
        ).reset_index(drop=True)

        self.movies["genres"] = self.movies["genres"].fillna("")

        self.vectors = [
            Counter((overview + " " + genre).lower().split())
            for overview, genre in zip(
                self.movies["overview"],
                self.movies["genres"]
            )
        ]

        self.norms = [
            sqrt(sum(v * v for v in vector.values()))
            for vector in self.vectors
        ]

    def recommend(self, title, top_n=5):
        matches = self.movies.index[
            self.movies["title"] == title
        ]

        if len(matches) == 0:
            return []

        index = matches[0]
        target = self.vectors[index]
        scores = []

        for i, vector in enumerate(self.vectors):
            if i == index:
                continue

            dot = sum(
                count * vector.get(word, 0)
                for word, count in target.items()
            )

            denominator = self.norms[index] * self.norms[i]
            score = dot / denominator if denominator else 0
            scores.append((score, i))

        scores.sort(reverse=True)

        return [
            self.movies.iloc[i]["title"]
            for _, i in scores[:top_n]
        ]