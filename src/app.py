from fastapi import FastAPI,HTTPException
from .schema.index import Post

app = FastAPI()


""" texts = {
    "en": "Hello, World!",
    "es": "¡Hola, Mundo!",\
    "fr": "Bonjour le monde!",
    "de": "Hallo, Welt!",
    "it": "Ciao, Mondo!", 
    "jp": "こんにちは、世界！"
} """

""" @app.get("/")
def read_root():
    return texts
  
@app.get("/greet/{lang_code}")
def greet(lang_code: str):
  if lang_code not in texts:
    raise HTTPException(status_code=404, detail="Language not supported")
  greeting = texts.get(lang_code, texts["en"])
  return {"message": greeting}
  
@app.get("/texts")
def get_texts(limit: int = None):
    if limit is not None:
        return list(texts.values())[:limit]
    return texts """
    
    
    
@app.post("/post")
def upload_posts(post: Post) -> Post:
    return {"title": post.title, "contentNew": post.content}