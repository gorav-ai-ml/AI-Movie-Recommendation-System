import streamlit as st
from recommendation import MovieRecommender

st.set_page_config(
    page_title="AI Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 AI Movie Recommendation System")

st.write("Select a movie to get similar recommendations.")


@st.cache_resource
def load_model():
    return MovieRecommender()


model = load_model()

selected_movie = st.selectbox(
    "Select a Movie",
    model.movies["title"].tolist()
)

if st.button("Get Recommendations"):
    recommendations = model.recommend(selected_movie)

    st.subheader("Recommended Movies")

    for i, movie in enumerate(recommendations, 1):
        st.write(f"{i}. {movie}")