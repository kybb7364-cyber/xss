from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import html

app = FastAPI()

comments = []

class Comment(BaseModel):
    text: str

@app.post("/comments")
def add_comment(comment: Comment):
    comments.append(comment.text)
    return {"message": "댓글 저장 완료", "count": len(comments)}

@app.get("/unsafe", response_class=HTMLResponse)
def unsafe_board():
    items = ""
    for text in comments:
        items += f"<li>{text}</li>"
    return f"<h1>위험한 게시판 (XSS 막지 않음)</h1><ul>{items}</ul>"

@app.get("/safe", response_class=HTMLResponse)
def safe_board():
    items = ""
    for text in comments:
        items += f"<li>{html.escape(text)}</li>"
    return f"<h1>안전한 게시판 (XSS 막음)</h1><ul>{items}</ul>"

@app.delete("/comments")
def clear_comments():
    comments.clear()
    return {"message": "댓글 전체 삭제"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)