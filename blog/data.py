from dataclasses import dataclass,field
from datetime import datetime
from typing import List,Optional

#Model
@dataclass
class Post:
    id: int
    title: str
    content: str
    author: str="Anonymous"
    created_at: datetime=field(default=datetime.now())
    updated_at: Optional[datetime]=None

_POSTS:List[Post]=[]
_NEXT_ID:int=1

def _next_id()->int:
    global _NEXT_ID
    nid=_NEXT_ID
    _NEXT_ID += 1
    return nid

def all_posts()->List[Post]:
    return sorted(_POSTS,key=lambda post: post.created_at, reverse=True)

def get_post(pid: int)->Optional[Post]:
    return next((p for p in _POSTS if p.id == pid), None)

def add_post(title:str,content:str,author:str="Anonymous")->Post:
    p=Post(id=_next_id(),title=title,content=content,author=author)
    _POSTS.append(p)
    return p

def update_post(pid:int,title:str,content:str,author:str)->Post:
    p=get_post(pid)
    if not p:
        return None
    p.title=title
    p.content=content
    p.author=(author or "Anonymous").strip()
    p.updated_at=datetime.now()
    return p

def delete_post(pid:int)->bool:
    p=get_post(pid)
    if not p:
        return False
    _POSTS.remove(p)
    return True

def seed():
    if _POSTS:
        return
    add_post("Welcome to Blog","This is the first post.")
    add_post("Django Mvt","Today's post.")

