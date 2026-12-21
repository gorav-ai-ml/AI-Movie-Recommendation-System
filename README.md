# AI Movie Recommendation System

A Streamlit app that recommends five similar movies using cosine similarity and displays posters from TMDB.

## Features
- Movie selection and top 5 recommendations
- Similarity based on movie overviews and genres
- Movie posters through the TMDB API

## Setup

1. Download the TMDB 5000 Movie Dataset.
2. Place `tmdb_5000_movies.csv` in the project root.
3. Install the dependencies:

   pip install -r requirements.txt

4. Create a `.env` file in the project root and add your TMDB v4 Read Access Token:

   TMDB_READ_ACCESS_TOKEN=your_token_here

5. Start the app:

   python -m streamlit run app.py

Keep your `.env` file private. Do not upload your token to GitHub.