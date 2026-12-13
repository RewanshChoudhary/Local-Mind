


class AppError(Exception):
    """BASE CLASS FOR APP ERRORS"""

class ValueError(AppError):
    pass
class ValidationError(AppError):
    pass
