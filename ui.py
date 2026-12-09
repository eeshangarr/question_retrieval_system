import streamlit as st
import subprocess
import uuid
from pathlib import Path
import os
import json

st.set_page_config(initial_sidebar_state="collapsed")

st.markdown(
    """
<style>
    [data-testid="collapsedControl"] {
        display: none
    }
</style>
""",
    unsafe_allow_html=True,
)

st.title("Question Retrieval System")

upload_id = uuid.uuid4()

with st.form("notes_upload", clear_on_submit = True):
    files = st.file_uploader("Upload your notes: ", accept_multiple_files = True, type = ["txt"])
    label = "How would you like to practice?"
    options = ("Topic-Based Practice", "Random Practice")
    practice_type = st.selectbox(label, options)
    top_k = st.slider(label = "How many questions would you like to practice?", min_value = 1, max_value = 20)
    st.session_state["practice_type"] = practice_type
    st.session_state["top_k"] = top_k 
    submitted = st.form_submit_button("Submit")

with st.expander("I'm not sure how I'd like to practice."):
    st.write("**Topic-Based Practice** allows you to retrieve questions based on a specific topic.")
    st.write("**Random Practice** allows you retrieve a random selection of questions from your notes.")

if len(files) > 0 and submitted:
    st.success("Your files were uploaded succesfully!") 
    
    id = uuid.uuid4()

    st.session_state["id"] = id
    
    index_path = f"./indexes/{id}"
    Path(index_path).mkdir(exist_ok=True)

    notes_directory = f"./notes/{id}"
    Path(notes_directory).mkdir(exist_ok=True)
    
    for file in files:
      file_path = os.path.join(notes_directory, file.name)
      with open(file_path, "wb") as f:
          f.write(file.getbuffer())

    notes = os.listdir(notes_directory)

    j = 0
    for note in notes:
        with open(notes_directory + f"/{note}", "r") as f:
            lines = []
            for line in f:
                if not line.strip():
                    continue
                lines.append(line.strip())
            for i in range(0, len(lines), 2):
                group = lines[i : i + 2]
                question = group[0]
                answer = group[1]
                
                j += 1
                data = {
                    "id" : f"doc{j}",
                    "contents" : f"{question}{answer}" 
                }

                with open(f"./jsons/doc{j}.json", "w", encoding = "utf-8") as file:
                    json.dump(data, file, indent = 4)

    command = [
            "python", "-m", "pyserini.index.lucene", 
            "--collection", "JsonCollection", "--input", 
            "jsons", "--index", index_path, "--generator", 
            "DefaultLuceneDocumentGenerator", "--threads", "1", 
            "--storePositions", "--storeDocvectors", "--storeRaw"
            ]
    
    subprocess.run(command)
    
    st.switch_page("./pages/chat.py")
else:
    st.error("Your files were not uploaded successfully.")