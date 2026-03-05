from pydantic import BaseModel

class CommentRequest(BaseModel):
    text: str

class ApprovalRequest(BaseModel):
    original_text: str
    ai_draft: str
    human_edit: str
    approved: bool

class AIResponse(BaseModel):
    sentiment: dict
    emotion: dict
    decision: dict
    pr_draft: str
