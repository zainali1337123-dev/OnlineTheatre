import streamlit as st
from data import movies

# ---------------- PAGE SETTINGS ---------------- #

st.set_page_config(
    page_title="🎬 Online Theatre",
    page_icon="🎬",
    layout="wide"
)

# ---------------- LOAD CSS ---------------- #

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ---------------- HEADER ---------------- #

st.title("🎬 Online Theatre")

st.write(
    "Welcome to your personal online movie theatre."
)

st.divider()

# ---------------- SIDEBAR ---------------- #

st.sidebar.header("👤 User Information")

name = st.sidebar.text_input("Enter your name")

age = st.sidebar.number_input(
    "Enter your age",
    min_value=0,
    max_value=120,
    value=18
)

# ---------------- VALIDATION ---------------- #

if age == 0:
    st.info("Please enter your age.")
    st.stop()

if age <= 13:
    st.error("❌ You are not eligible to watch movies.")
    st.stop()

# ---------------- USER NAME ---------------- #

if name.strip() == "":
    name = "Guest"

name = name.capitalize()

# ---------------- USER GROUP ---------------- #

if 13 < age < 18:

    group = "Teen"

elif 18 <= age < 60:

    group = "Adult"

else:

    group = "Classic"

# ---------------- WELCOME ---------------- #

st.success(f"Welcome, {name} 👋")

st.subheader(f"🎥 {group} Movies")

# ---------------- CATEGORY ---------------- #

category = st.selectbox(
    "Choose a genre",
    list(movies[group].keys())
)

# ---------------- SEARCH ---------------- #

search = st.text_input(
    "🔎 Search movies"
)

movie_list = movies[group][category]

# ---------------- SEARCH FILTER ---------------- #

if search:

    movie_list = [

        movie

        for movie in movie_list

        if search.lower() in movie["title"].lower()

    ]

# ---------------- DISPLAY MOVIES ---------------- #

if movie_list:

    cols = st.columns(3)

    for i, movie in enumerate(movie_list):

        with cols[i % 3]:

            st.image(
                movie["image"],
                use_container_width=True
            )

            st.subheader(movie["title"])

            st.link_button(
                "▶️ Watch Now",
                movie["link"],
                use_container_width=True
            )

else:

    st.warning("No movies found.")

# ---------------- FOOTER ---------------- #

st.divider()

st.write("🎬 Online Theatre 2026")

st.write(f"Thank you for visiting, {name}!")