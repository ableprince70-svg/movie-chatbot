import streamlit as st
import time

st.set_page_config(page_title="Movie Assistant Bot", page_icon="🎬", layout="wide")

st.title("🎬 Movie Assistant Bot")

st.write("Find movie suggestions or ask the bot about genres!")

st.divider()

# -------- MOVIE SECTIONS --------

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("🔥 Popular Movies")
    st.write("• Interstellar")
    st.write("• The Dark Knight")
    st.write("• Inception")

with col2:
    st.subheader("⭐ Top Rated")
    st.write("• Shawshank Redemption")
    st.write("• The Godfather")
    st.write("• Fight Club")

with col3:
    st.subheader("🍿 Trending")
    st.write("• Dune")
    st.write("• Oppenheimer")
    st.write("• Avatar")

st.divider()

# -------- CHATBOT CENTER --------

st.subheader("💬 Chat with the Movie Bot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

def chatbot_response(user_input):

    text = user_input.lower()

    if "hello" in text or "hi" in text:
        return "Hi there! 🎬 Tell me what type of movie you like."

    elif "action" in text:
        return "🔥 Action picks: John Wick, Mad Max Fury Road, The Dark Knight."

    elif "comedy" in text:
        return "😂 Comedy picks: Superbad, The Hangover, Rush Hour."

    elif "romance" in text or "romantic" in text:
        return "❤️ Romantic movies: Titanic, The Notebook, La La Land."

    elif "horror" in text:
        return "👻 Horror suggestions: The Conjuring, Insidious, A Quiet Place."

    elif "sci fi" in text or "science fiction" in text:
        return "🚀 Sci-Fi movies: Interstellar, The Matrix, Inception."

    elif "thriller" in text:
        return "🔎 Thriller movies: Se7en, Gone Girl, Shutter Island."

    elif "best movie" in text:
        return "Many consider The Shawshank Redemption one of the best movies ever."

    elif "actor" in text:
        return "Some popular actors are Leonardo DiCaprio, Robert Downey Jr., and Tom Cruise."

    elif "director" in text:
        return "Famous directors include Christopher Nolan, Steven Spielberg, and Quentin Tarantino."

    elif "recommend" in text or "suggest" in text:
        return "Tell me your favorite genre and I'll recommend something!"

    elif "bye" in text:
        return "Enjoy your movie night! 🍿"

    else:
        return "Try asking about genres like action, comedy, romance, horror, sci-fi, or thriller."

prompt = st.chat_input("Ask about movies...")

if prompt:

    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role":"user","content":prompt})

    response = chatbot_response(prompt)

    with st.chat_message("assistant"):

        placeholder = st.empty()

        full = ""

        for word in response.split():

            full += word + " "

            time.sleep(0.04)

            placeholder.markdown(full)

    st.session_state.messages.append({"role":"assistant","content":response})

st.divider()

# -------- GENRE BUTTONS --------

st.subheader("🎥 Quick Genres")

col1, col2, col3, col4, col5 = st.columns(5)

if col1.button("Action"):
    st.write("🔥 Action movies involve exciting fights and adventures.")

if col2.button("Comedy"):
    st.write("😂 Comedy movies are designed to make you laugh.")

if col3.button("Romance"):
    st.write("❤️ Romance movies focus on love stories.")

if col4.button("Horror"):
    st.write("👻 Horror movies aim to scare the audience.")

if col5.button("Sci-Fi"):
    st.write("🚀 Sci-Fi movies explore futuristic science and technology.")