class CFAFRAError(Exception):
    """Base exception for the package."""


class UnbalancedEntryError(CFAFRAError):
    """Raised when journal-entry debits and credits do not match."""


class UnbalancedBalanceSheetError(CFAFRAError):
    """Raised when assets do not equal liabilities plus equity."""


class RatioInputError(CFAFRAError):
    """Raised when a ratio cannot be computed from the supplied inputs."""
