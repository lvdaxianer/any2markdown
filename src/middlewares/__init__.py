from .log_requests import binding_log_requests
from fastapi import FastAPI

def mount_middlewares(app: FastAPI):
    """
    构建 logging 的方法
    
    :param app: fast api 实例
    """
    for fn in [binding_log_requests]:
        fn(app=app)

__all__ = ["mount_middlewares"]
