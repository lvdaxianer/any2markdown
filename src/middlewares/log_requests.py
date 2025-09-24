from fastapi import FastAPI, Request, Response
from loguru import logger

def binding_log_requests(app: FastAPI):
    """
    构建请求日志

    :param app: FastAPI 请求实例
    """

    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        """
        请求日志的函数

        :param request: 这是请求实例
        :param call_next: 要执行下一个函数
        """

        # 记录请求信息
        logger.debug(f"Request: {request.method} {request.url}")
        logger.debug(f"Headers: {request.headers}")
        logger.debug(f"Query Params: {request.query_params}")
        logger.debug(f"Path Params: {request.path_params}")

        response = await call_next(request)
        return response