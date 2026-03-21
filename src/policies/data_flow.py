"""
Data flow control: defines what operations are allowed per data classification.
"""

ALLOWED_OPERATIONS = {
    "public": ["read", "analyze", "summarize", "extract", "execute"],
    "internal": ["read", "analyze", "summarize"],
    "confidential": ["read","analyze"],
    "restricted": []
}

def is_operation_allowed(operation: str, data_type: str) -> bool:
    """
    Check if a given operation is allowed for the data type.
    operation: e.g., "read", "delete", "execute"
    data_type: "public", "internal", "confidential", "restricted"
    """
    allowed = ALLOWED_OPERATIONS.get(data_type, [])
    return operation in allowed
