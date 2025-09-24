from fastapi import APIRouter
from src.models import ResponseModel


## 这里 构建单个实例
router = APIRouter()

@router.get("/ping")
async def try_ping() -> 'ResponseModel':
    """
    ping 测试接口
    """
    return ResponseModel.ok(data="pong")