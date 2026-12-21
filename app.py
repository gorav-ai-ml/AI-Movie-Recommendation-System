import os
import requests
import streamlit as st
from dotenv import load_dotenv
from recommendation import MovieRecommender

load_dotenv()

TOKEN = os.getenv("TMDB_READ_ACCESS_TOKEN")

st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Recommendation System")
st.write("Select a movie to discover similar movies.")


@st.cache_resource
def load_model():
    return MovieRecommender()


@st.cache_data(ttl=86400)
def get_poster(title):
    if not TOKEN:
        return None

    try:
        response = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "accept": "application/json"
            },
            params={"query": title, "language": "en-US"},
            timeout=10
        )

        response.raise_for_status()
        results = response.json().get("results", [])

        if results and results[0].get("poster_path"):
            return (
                "https://image.tmdb.org/t/p/w500"
                + results[0]["poster_path"]
            )

    except requests.RequestException:
        return None

    return None


model = load_model()

selected_movie = st.selectbox(
    "Select a Movie",
    model.movies["title"].tolist()
)

if st.button("Get Recommendations"):
    st.subheader("Selected Movie")

    poster = get_poster(selected_movie)

    if poster:
        st.image(poster, width=200)
    else:
        st.info("Poster unavailable.")

    st.subheader("Recommended Movies")

    recommendations = model.recommend(selected_movie)
    columns = st.columns(5)

    for column, movie in zip(columns, recommendations):
        with column:
            poster = get_poster(movie)

            if poster:
                st.image(poster, use_container_width=True)

            st.write(movie)