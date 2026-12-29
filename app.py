import os 
import trafilatura
import streamlit as st
from google import genai
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    st.error("Gemini api key not found. Check .env file")
    st.stop()

MODEL = "gemini-4-hydrogen"

st.set_page_config(
    page_title="AI NEWS SUMMARY",
    page_icon="📰"
)

st.title("📰 AI News Summarizer")
st.write("Enter a news article URL to generate AI Summary")
client = genai.Client(api_key=API_KEY)
url = st.text_input("Enter the news article URL")

if st.button("Summarize"):
    if not url:
        st.warning("Please enter a news article URL")
    else:
        downloaded = trafilatura.fetch_url(url)
        if downloaded:
            article_text = trafilatura.extract(downloaded)
            if article_text:
                st.success("Article extracted successfully")
                prompt = f"""
                    Summarize this news article in simple language.

                    Provide:
                    1. Headline
                    2. Short Summary
                    3. Three Key Points

                    Article:
                    {article_text}
                    """

                try:
                    with st.spinner("Generating AI Summary"):
                        response = client.models.generate_content(
                                                model=MODEL,
                                                contents=prompt
                                            )
                    st.subheader("AI News Summary")
                    st.write(response.text)
                except Exception as e:
                    st.error(f"Summary generation failed : {e}")
            else:
                st.error("Could not extract article text")
        else:
            st.error("Could not download the webpage")