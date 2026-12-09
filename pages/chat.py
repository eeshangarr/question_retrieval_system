import streamlit as st
from pyserini.search.lucene import LuceneSearcher
from pathlib import Path
import json
import uuid
import random
import os 

st.session_state.messages = []

if st.session_state["practice_type"] == "Topic-Based Practice":
    st.title("Topic-Based Practice")
    if prompt := st.chat_input():
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        index_path = f"./indexes/{st.session_state["id"]}"
        Path(index_path).mkdir(exist_ok=True)

        searcher = LuceneSearcher(index_path)
        hits = searcher.search(prompt)

        response = ""
        contents = []
        
        for i in range(len(hits)):
            hit = hits[i]
            document = searcher.doc(hit.docid)
            document = json.loads(document.raw())
            contents.append(document["contents"])
        
        contents = contents[:int(st.session_state["top_k"])]

        if len(contents) == 0:
            st.error("No relevant documents were found. Please try again.")

        for i, content in enumerate(contents):
            key = uuid.uuid4()
            st.write(content.split("?")[0] + "?")
            st.text_input("Enter your answer here!", key=key, on_change = "ignore")
            with st.expander("Answer:"):
                st.write(content.split("?")[1])

        st.session_state.messages.append({"role": "assistant", "content": response})

elif st.session_state["practice_type"] == "Random Practice":
        st.title("Random Practice")
        jsons_directory = "./jsons/"
        
        items = []
        for filename in os.listdir(jsons_directory):
            if filename.endswith(".json"):
                filepath = os.path.join(jsons_directory, filename)
                with open(filepath, "r", encoding = "utf-8") as f:
                    items.append(json.load(f)["contents"])

        contents = random.sample(items, k = int(st.session_state["top_k"]))
        for i, content in enumerate(contents):
            key = uuid.uuid4()
            st.write(content.split("?")[0] + "?")
            st.text_input("Enter your answer here!", key=key, on_change = "ignore")
            with st.expander("Answer:"):
                st.write(content.split("?")[1])
