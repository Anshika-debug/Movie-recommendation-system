import streamlit as st
import pickle
import pandas as pd
import zipfile
st.set_page_config(
    page_title="CineMatch | Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
    <style>
    div.stButton > button:first-child {
        background-color: #e50914;
        color: white;
        border-radius: 10px;
        font-size: 18px;
        font-weight: bold;
        height: 3em;
        width: 100%;
        border: none;
        transition: all 0.3s ease-in-out;
    }
    div.stButton > button:first-child:hover {
        background-color: #ff1e27;
        transform: scale(1.02);
        box-shadow: 0px 4px 15px rgba(229, 9, 20, 0.4);
    }
    .movie-card-text {
        font-size: 16px;
        font-weight: 600;
        text-align: center;
        padding: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)),reverse = True,key = lambda x:x[1])[1:6]
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

with zipfile.ZipFile('similarity_light.zip', 'r') as z:
    with z.open('similarity_light.pkl') as f:
        similarity = pickle.load(f)


st.title('🎬 Movie Recommender System')

st.caption('Your AI-powered personal movie matching engine. Find your next watch instantly.')
st.markdown("---")

left_spacer, center_box, right_spacer = st.columns([1, 2, 1])

with center_box:
    selected_movie_name = st.selectbox(
        '🍿 Select or type a movie you love:',
        movies['title'].values
    )

    st.write("")
    btn_click = st.button('Get Recommendations ✨')

st.markdown("---")

if btn_click:
    recommendations = recommend(selected_movie_name)

    st.subheader("🎉 You might also enjoy:")
    st.write("")

    cols = st.columns(5)

    for idx, movie in enumerate(recommendations):
        with cols[idx]:
            with st.container(border=True):
                st.markdown("<h2 style='text-align: center; margin:0;'>📽️</h2>", unsafe_allow_html=True)
                st.markdown(f"<div class='movie-card-text'>{movie}</div>", unsafe_allow_html=True)

                formatted_query = movie.replace(" ", "+")
                st.link_button("🍿 Watch Trailer",
                               f"https://www.youtube.com/results?search_query={formatted_query}+official+trailer",
                               use_container_width=True)






