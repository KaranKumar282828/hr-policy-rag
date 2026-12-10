### STEPS TO PRACTICE

1. Install uv

```
pip install uv
```

2. Create a venv

```
uv venv hrpolicyrag
```

3. Activate a venv

```
hrpolicyrag\Scripts\activate
```



### STEPS FOR GIT AND GITHUB

1. Install Git
2. Make an id on github
3. Make a repository on github
Don't Touch anything

```
git init
```

```
git add .
```

```
git commit -m "Some message"
```

```
git push
```



### MAKE requirements file

```
python-dotenv

langchain
langchain-core
langchain-community

## LLM Providers
langchain-groq
langchain-text-splitters

## Vector Stores
faiss-cpu

## notebook
jupyter
ipykernel

## web app
streamlit
```




markdown
## Python `os` & `.env`
**Gotcha:** `os` does NOT read `.env` files on its own—run `load_dotenv()` first to load keys into `os.environ`.

| Task | Code |
| :--- | :--- |
| Read env variable (safe) | `os.getenv("GROQ_API_KEY")` |
| Read env variable (strict) | `os.environ["GROQ_API_KEY"]` |
| Set env variable | `os.environ["GROQ_API_KEY"] = "key"` |
| Join folder + file path | `os.path.join("data", "file.txt")` |
| Check if file/folder exists | `os.path.exists("data/file.txt")` |
| Get file name / folder name | `os.path.basename(p)` / `os.path.dirname(p)` |
| Get current directory | `os.getcwd()` |
| Create folder safely | `os.makedirs("output", exist_ok=True)` |
| List files in folder | `os.listdir("data")` |
| Delete a file | `os.remove("temp.txt")` |