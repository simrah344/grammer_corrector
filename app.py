import streamlit as st
from backend_process import backend_process

st.title("Grammar Auto-Corrector")

user_input = st.text_area("Enter a sentence:")

if st.button("Check Grammar"):
    if user_input:
        corrected, errors, pos_tags = backend_process(user_input)

        st.subheader("Corrected Sentence")
        st.write(corrected)

        st.subheader("Errors")
        for e in errors:
            st.write(e)

        st.subheader("POS Tags")
        for word, tag in pos_tags:
            st.write(f"{word} → {tag}")