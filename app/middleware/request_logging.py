import logging
import time
import uuid
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger=logging.getLogger(__name__)
class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Logs every incoming requests and outgoing response"""
    async def dispatch(self, request: Request, call_next):
        request_id=str(uuid.uuid4())
        request.state.request_id=request_id
        logger.info(
            "Incoming Request | id=%s | %s %s",
            request_id,
            request.method,
            request.url.path,
        )
        start = time.perf_counter()

        response = await call_next(request)

        duration = int((time.perf_counter() - start) * 1000)
        logger.info(
            "Completed Request | id=%s | status=%s | duration=%sms",
            request_id,
            response.status_code,
            duration,
        )
        response.headers["X-Request-ID"] = request_id

        return response