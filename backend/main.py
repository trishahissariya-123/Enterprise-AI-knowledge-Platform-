from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.chat import router as chat_router
from app.api.v1.documents import router as document_router
from app.core.logger import configure_logging
from app.middleware.request_logging import RequestLoggingMiddleware
from app.core.exception_handler import register_exception_handlers


configure_logging()

app=FastAPI(title=settings.APP_NAME,
            version= settings.APP_VERSION)


app.add_middleware(RequestLoggingMiddleware)
register_exception_handlers(app)
app.include_router(chat_router)
app.include_router(document_router)
