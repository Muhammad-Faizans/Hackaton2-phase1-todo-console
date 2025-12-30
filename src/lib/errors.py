class ValidationError(Exception):
    """
    Exception raised when input validation fails.
    
    Attributes:
        message: Human-readable error message
        code: Error code ("VALIDATION_ERROR")
    """
    
    def __init__(self, message: str):
        """
        Initialize the ValidationError.
        
        Args:
            message: Human-readable error message
        """
        self.message = message
        self.code = "VALIDATION_ERROR"
        super().__init__(self.message)


class NotFoundError(Exception):
    """
    Exception raised when a requested resource doesn't exist.
    
    Attributes:
        message: Human-readable error message
        code: Error code ("NOT_FOUND_ERROR")
    """
    
    def __init__(self, message: str):
        """
        Initialize the NotFoundError.
        
        Args:
            message: Human-readable error message
        """
        self.message = message
        self.code = "NOT_FOUND_ERROR"
        super().__init__(self.message)