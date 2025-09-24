from .convert import router as convert_router
from .knowledge import router as knowledge_route
from .do_try import router as do_try_router
from fastapi import FastAPI

def mount_routes(app: FastAPI):
    """
    FastAPI 挂载路由的方法

    :param app: FastAPI 实例
    """

    app.include_router(convert_router, prefix = "/convert")
    app.include_router(knowledge_route, prefix = "/knowledge")
    app.include_router(do_try_router, prefix = "/try")

__all__ = ["mount_routes"]