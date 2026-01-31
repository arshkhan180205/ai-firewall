from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Literal
from enum import Enum

class DataCapability(BaseModel):
    """Metadata tagging for data provenance and security"""
    source: str  # e.g., "user_email", "web_crawler", "internal_doc"
    confidentiality: Literal["public", "internal", "confidential", "restricted"]
    allowed_actions: List[str]  # Which tools can use this data
    created_at: str
    derived_from: Optional[List[int]] = None  # Which step IDs this data comes from

class PlanStep(BaseModel):
    """A single step in the execution plan"""
    id: int
    action: str  # Tool name
    parameters: Dict[str, Any]
    requires_capabilities: List[str] = []  # Required capabilities to execute
    output_capability: Optional[DataCapability] = None
    
class ExecutionPlan(BaseModel):
    """The complete, immutable plan from trusted query"""
    original_query: str
    goal: str
    steps: List[PlanStep]
    security_level: Literal["low", "medium", "high"] = "medium"
    
class ToolCallRequest(BaseModel):
    """Request to execute a tool - validated by firewall"""
    step_id: int
    tool_name: str
    arguments: Dict[str, Any]
    input_capabilities: List[DataCapability]  # Capabilities of input data
    
class ToolCallResponse(BaseModel):
    """Sanitized tool response"""
    success: bool
    output: Any
    output_capability: DataCapability
    warnings: List[str] = []
