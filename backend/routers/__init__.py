from fastapi import APIRouter
from .todo_router import router as todo_router
from .tag_router import router as tag_router

router = APIRouter()
router.include_router(todo_router)
router.include_router(tag_router)