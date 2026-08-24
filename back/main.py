from fastapi import FastAPI, APIRouter

app=FastAPI()
router=APIRouter(
    prefix='/llm',
    tags=['llm']
)

