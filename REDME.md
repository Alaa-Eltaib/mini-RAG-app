# mini-rag

This is a minimal implementation of the RAG (Retrieval-Augmented Generation) model for question answering.

---

## Requirements

- Python 3.8 or later  
- Install Python using MiniConda  

---

## 1) Download and Install MiniConda

Download and install MiniConda from the official website:

https://www.anaconda.com/docs/getting-started/miniconda/main#quick-command-line-install

---

## 2) Create a New Environment

Create a new environment using the following command:

```bash
conda create -n mini-rag python=3.8
````

---

## 3) Activate the Environment

Activate the environment:

```bash
conda activate mini-rag
```

---

## 4) (Optional) Setup Your Command Line Interface for Better Readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\$ "
```

---

## 5) Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

---

## 6) Setup the Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Open the `.env` file and set your environment variables, for example:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

---

Your **mini-rag** project is now ready to use.

# Run fast api server

``
 uvicorn main:app --reload --host 0.0.0.0 --port  5000

``
