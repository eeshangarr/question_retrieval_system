# Question Retrieval System

Question Retrieval System is a web application that allows users to upload study notes, search for relevant questions, and practice answering questions.


##  How is the software implemented?

###  Technology Stack

The programming language used to develop the application is Python. In terms of components, I used a web framework called Streamlit to build the web interface, Pyserini for document indexing, and Lucene (via Anserini) to build and search the inverted index. In addition, the retrieval model I used was BM25.

### Document Processing and Indexing

To read upload files, the software reads each pair of lines, or question-answer pair, from each text file. Each question-answer pair is serialized into a JSON document containing a unique ID and contents field. The unique ID is assigned using the pair’s index in a for loop and the contents field contains the question-answer pair. These JSON documents are passed to Pyserini’s indexer to build a Lucene inverted index using BM25.

### Query Processing and Retrieval

For query retrieval, the software uses Pyserini’s LuceneSearcher. It searches the Lucene index when a user submits a query. It retrieves matching documents and ranks them using BM25.  

Note: The system tracks the document ID and BM25 score for each retrieved document to provide a measure of retrieval effectiveness.

### User Interface

To build the Streamlit interface, I used Streamlit’s built-in widgets and functions to create elements, handle user input, and manage page navigation. 

On the upload notes page, I created a form with two widgets within it: a file uploader and submission button. The file uploader is enabled to accept multiple files and after they have been uploaded, the user clicks the submit button which opens the chat page using a navigation function. 

On the chat page, I used chat widgets to allow users to submit queries and view the retrieved question-answer pairs. 
The retrieved question-answer pairs are displayed using expander components and display functions.

There is a text input field where a user can submit a query and upon submission it uses LuceneSearcher to search for relevant documents and ranks them using BM25. I chose not to track the previous messages and each query is an independent request.

## How do you use the software?

### Clone the Repository

Clone the local repository to your local machine: <br>
`git clone https://github.com/eeshangarr/question_retrieval_system`

Navigate to the project directory: <br>
`cd question_retrieval_system`

### Python Installation  

#### Do you have Python installed?

Before running the application, make sure that Python 3 is installed on your system.

Run:
`python --version` or `python3 --version`

If Python is installed, the command will display its version number. Otherwise, follow the instructions below to download Python to your system.

#### Install Python

Download Python from the official website: https://www.python.org/downloads/

Select the appropriate download according to your system and follow the instructions.

You can verify installation by reopening the terminal and running: 

`python --version` or `python3 --version`

### Install Pyserini

This application uses Pyserini for document indexing and retrieval. To set up Pyserini on your machine, please follow the official installation documentation: https://github.com/castorini/pyserini.  

Note: Windows users need to set up Pyserini through Windows Subsytem for Linux (WSL).

### Create a Python Virtual Environment

Create a virtual environment:
`python -m venv venv`

Activate the virtual environment:

Windows (PowerShell):
`venv\Scripts\Activate.ps1`

Linux / WSL / macOS
`source venv/bin/activate`

### Install Project Dependencies 
`pip install -r requirements.txt`

### Run the Application
`streamlit run ui.py`

Streamlit will start a local web server where you can access the application.

## How to Use the Application
1. Open your local web server using the URL displayed in the terminal where you ran `streamlit run ui.py`. 

2. Ensure your documents are in `.txt` format and follow the required question-and-answer structure. Each question and answer pair must be separated by a blank line. 
  - You can use the documents in the `examples` directory if you do not have any documents.

3. Upload your documents using the file uploader on the upload page. 

4. Select how you would like to practice. There are two options: topic-based practice and random practice.

5. Select the amount of questions you want to practice using the slider. 

6. Hit the submit button.

7. After hitting submit, you will be directed to one of two pages:
- Topic-Based Practice: Here, you can enter a query related to your notes. It will return the relevant practice questions, a text field to enter your answers, and an expandable section containing the correct answers.
- Random Practice: Here, you will see random practice questions from your notes, a text field to enter your answers, and an expandable section containing the correct answers.




