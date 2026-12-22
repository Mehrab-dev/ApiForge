
class AppException(Exception):
    default_message = "Internal server error"
    default_status_code = 500

    def __init__(self, message: str | None = None, status_code: int | None = None):
        self.message = message if message is not None else self.default_message
        self.status_code = status_code if status_code is not None else self.default_status_code
        super().__init__(self.message)



class BadRequestException(AppException):
    default_message = "Bad request"
    default_status_code = 400


class UnauthorizedException(AppException):
    default_message = "Authentication required"
    default_status_code = 401


class ForbiddenException(AppException):
    default_message = "Permission denied"
    default_status_code = 403


class NotFoundException(AppException):
    default_message = "Resource not found"
    default_status_code = 404


class ConflictException(AppException):
    default_message = "Resource already exists"
    default_status_code = 409


class UnprocessableEntityException(AppException):
    default_message = "Unprocessable entity"
    default_status_code = 422


class InternalServerException(AppException):
    default_message = "Internal server error"
    default_status_code = 500