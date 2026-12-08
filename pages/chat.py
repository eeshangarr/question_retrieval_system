import streamlit as st
from pyserini.search.lucene import LuceneSearcher
from pathlib import Path
import json
import uuid 

st.title("Question Retrieval System")
st.session_state.messages = []

if prompt := st.chat_input():
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    index_path = f"./indexes/{st.session_state["id"]}"
    Path(index_path).mkdir(exist_ok=True)

    print(f"index_path in chat.py: {index_path}")

    searcher = LuceneSearcher(index_path)
    hits = searcher.search(prompt)

    response = ""
    contents = []
    for i in range(len(hits)):
        hit = hits[i]
        document = searcher.doc(hit.docid)
        document = json.loads(document.raw())
        contents.append(document["contents"])
        print(f"Document ID: {hit.docid}")
        print(f"BM25 Score: {hit.score}")

    if len(contents) == 0:
        st.error("No relevant documents were found. Please try again.")

    for i, content in enumerate(contents):
        key = uuid.uuid4()
        st.write(content.split("?")[0] + "?")
        st.text_input("Enter your answer here!", key=key, on_change = "ignore")
        with st.expander("Answer:"):
            st.write(content.split("?")[1])

    st.session_state.messages.append({"role": "assistant", "content": response})