
class SupplyChainException(Exception):
    """Base exception for SupplyChain360-AI."""

    def __init__(self, message):
        self.message = message
        super().__init__(message)


class DataIngestionError(SupplyChainException):
    """Raised when data extraction fails."""
    pass


class DataValidationError(SupplyChainException):
    """Raised when data validation fails."""
    pass


class DatabaseError(SupplyChainException):
    """Raised when database operations fail."""
    pass


class RetrievalError(SupplyChainException):
    """Raised when RAG retrieval fails."""
    pass


class MCPExecutionError(SupplyChainException):
    """Raised when MCP tool execution fails."""
    pass


class AgentExecutionError(SupplyChainException):
    """Raised when AI agent execution fails."""
    pass


class ForecastingError(SupplyChainException):
    """Raised when demand forecasting fails."""
    pass


class LLMError(SupplyChainException):
    """Raised when LLM operations fail."""
    pass


class ApprovalRequiredError(SupplyChainException):
    """Raised when human approval is required."""
    pass


class ConfigurationError(SupplyChainException):
    """Raised when application configuration is invalid."""
    pass
