# Raised when a requested item does not exist; the error handler turns it into a 404 response
class NotFoundError(Exception):
    pass
