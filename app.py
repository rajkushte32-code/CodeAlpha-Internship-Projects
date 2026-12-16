
import streamlit as st
import argostranslate.translate

st.set_page_config(
    page_title="Lingua Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0f2fe, #f3e8ff, #fce7f3);
}

.main .block-container {
    max-width: 850px;
    padding-top: 0.5rem;
    padding-bottom: 0.5rem;
}

h1 {
    color: #4338ca !important;
    text-align: center;
    font-size: 34px !important;
}

h2, h3 {
    color: #6d28d9 !important;
}

.stButton button, .stDownloadButton button {
    background: linear-gradient(90deg, #6366f1, #a855f7);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    height: 42px;
}

textarea {
    border-radius: 12px !important;
}
</style>
""", unsafe_allow_html=True)


# Languages
languages = {
    "English": "en",
    "Hindi": "hi",
    "Arabic": "ar",
    "Bengali": "bn",
    "Chinese": "zh",
    "Dutch": "nl",
    "French": "fr",
    "German": "de",
    "Indonesian": "id",
    "Italian": "it",
    "Japanese": "ja",
    "Korean": "ko",
    "Polish": "pl",
    "Portuguese": "pt",
    "Russian": "ru",
    "Spanish": "es",
    "Swahili": "sw",
    "Swedish": "sv",
    "Thai": "th",
    "Turkish": "tr",
    "Urdu": "ur",
    "Vietnamese": "vi"
}


# Session State
if "result" not in st.session_state:
    st.session_state.result = ""


# Header
st.title("🌍 Lingua Translator")

st.markdown(
    '<p style="text-align:center;color:#64748b;">'
    'Break Language Barriers • Connect the World'
    '</p>',
    unsafe_allow_html=True
)

st.divider()


# Language Selection
st.subheader("🌐 Select Languages")

col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "From Language",
        list(languages.keys())
    )

with col2:
    target_lang = st.selectbox(
        "To Language",
        list(languages.keys()),
        index=1
    )


# Text Input
st.subheader("✍️ Enter Your Text")

user_text = st.text_area(
    "Your Text",
    placeholder="Type or paste your text here...",
    height=110,
    label_visibility="collapsed"
)


# Translation
if st.button("✨ Translate Now", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text first!")

    elif source_lang == target_lang:
        st.warning("Please select two different languages!")

    else:
        try:
            installed = argostranslate.translate.get_installed_languages()

            source = next(
                x for x in installed
                if x.code == languages[source_lang]
            )

            target = next(
                x for x in installed
                if x.code == languages[target_lang]
            )

            english = next(
                x for x in installed
                if x.code == "en"
            )

            translated_text = user_text.strip()

            # Source language to English
            if source.code != "en":
                translator1 = source.get_translation(english)
                translated_text = translator1.translate(
                    translated_text
                )

            # English to Target language
            if target.code != "en":
                translator2 = english.get_translation(target)
                translated_text = translator2.translate(
                    translated_text
                )

            st.session_state.result = translated_text

            st.success("Translation completed successfully!")

        except Exception as e:
            st.session_state.result = ""
            st.error(f"Translation failed: {e}")


# Result
if st.session_state.result:
    st.divider()
    st.subheader("💜 Translation Result")

    st.text_area(
        "Translated Text",
        value=st.session_state.result,
        height=110
    )

    st.download_button(
        "⬇️ Download Translation",
        data=st.session_state.result,
        file_name="translation.txt",
        mime="text/plain",
        use_container_width=True
    )

    if st.button("🗑️ Clear Result", use_container_width=True):
        st.session_state.result = ""
        st.rerun()


# Footer
st.divider()

st.markdown(
    "<center style='color:#64748b;'>"
    "Made with ❤️ using Python & Streamlit"
    "</center>",
    unsafe_allow_html=True
)
