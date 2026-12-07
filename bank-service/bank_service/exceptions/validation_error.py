# Raised when request data is invalid; the error handler turns it into a 400 response
class ValidationError(Exception):

    def __init__(self, errors: list[str]):
        super().__init__(" ".join(errors))
        self.errors = errors
