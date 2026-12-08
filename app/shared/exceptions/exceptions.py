

class AppException(Exception):
    default_message: str = "An unexpected application error occurred."
    default_status_code: int = 500

    def __init__(self, message: str = ""):
        self.message = message or self.default_message
        self.status_code = self.default_status_code
        super().__init__(self.message)


class BadRequestException(AppException):
    default_message = "The request is invalid."
    default_status_code = 400


class UnauthorizedException(AppException):
    default_message = "Authentication is required."
    default_status_code = 401


class ForbiddenException(AppException):
    default_message = "You do not have permission to access this resource."
    default_status_code = 403


class NotFoundException(AppException):
    default_message = "The requested resource was not found."
    default_status_code = 404


class ConflictException(AppException):
    default_message = "A resource with the same data already exists."
    default_status_code = 409


class UnprocessableEntityException(AppException):
    default_message = "The request data could not be processed."
    default_status_code = 422


class InternalServerException(AppException):
    default_message = "An unexpected internal server error occurred."
    default_status_code = 500