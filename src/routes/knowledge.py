from fastapi import APIRouter
from ..models import ResponseModel
from pydantic import BaseModel
from ..llm import binding_chat_runnable 

## body 请求体
class QueryModel(BaseModel):
    query: str

## 这里 构建单个实例
router = APIRouter()

@router.post("/pooling")
async def knowledge_pooling(item: QueryModel) -> 'ResponseModel':
    """
    通过给定的内容，转换为语义清晰的markdown内容

    :param item: 传递的body, 其中包括 查询内容
    """

    response = binding_chat_runnable().invoke({"input": item.query})
    return ResponseModel.ok(data=response)