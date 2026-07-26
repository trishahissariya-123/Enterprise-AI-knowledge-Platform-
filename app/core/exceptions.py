class AppException(Exception):
    """
    Base application exception.
    """

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        error_code: str = "APPLICATION_ERROR",
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        super().__init__(message)


class LLMProviderException(AppException):
    """
    Raised when the LLM provider fails.
    """

    def __init__(self):
        super().__init__(
            message="LLM provider is temporarily unavailable.",
            status_code=503,
            error_code="LLM_PROVIDER_ERROR",
        )


class CacheException(AppException):
    """
    Raised when cache operations fail.
    """

    def __init__(self):
        super().__init__(
            message="Cache service unavailable.",
            status_code=503,
            error_code="CACHE_ERROR",
        )