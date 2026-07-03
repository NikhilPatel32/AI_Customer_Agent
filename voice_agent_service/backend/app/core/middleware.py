import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logger import app_logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request,
        call_next,
    ):

        request_id = str(uuid.uuid4())

        start = time.time()

        response = await call_next(request)

        duration = round(
            time.time() - start,
            3,
        )

        app_logger.info(
            f"{request_id} | "
            f"{request.method} | "
            f"{request.url.path} | "
            f"{response.status_code} | "
            f"{duration}s"
        )

        response.headers["X-Request-ID"] = request_id

        return response
