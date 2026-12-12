from typing import Any, Dict, List, Optional
from pydantic import BaseModel

class ComponentBase(BaseModel):
    formatting : float
    keywords : float
    content : float
    skill_validation : float
    ats_compatibility : float

class JDComparison(BaseModel):
   match_percentage : float
   semantic_similarity : float
   matched_keywords : List[str]
   missing_keywords : List[str]
   skill_gaps : List[str]

class SkillValidation(BaseModel):
    validated : List[Dict[str, Any]] = []  ## [{"skill": "Python", "validated": True}, {"skill": "Java", "validated": False} ] 
    unvalidated : List[str] = []           ## ["JavaScript", "C++"]
    validated_count : int = 0
    validation_pct : float = 0.0

class IssueDetails(BaseModel):
    issue_title : str
    severity_level : str
    ats_impact : str
    explanation : str
    where_it_appears : str
    how_to_fix : str
    action_items : List[str] = []
    example_improvement : str

class AnalysisResponse(BaseModel):
    ATS_score : float
    component_scores : ComponentBase
    issues_summary : List[str]
    detailed_feedback : List[IssueDetails]
    jd_match_analysis : Optional[JDComparison] = None
    skill_validation_details : Optional[SkillValidation] = None

    ats_score : float
    keyword_match : float = 0.0
    missing_keywords: List[str] = []
    suggestions: List[str] = []
    strengths: List[str] = []
    critical_issues: List[str] = []
    skills: List[str] = []
    jd_comparison: Optional[JDComparison] = None
    warnings: List[str] = []
    interpretation: str = ""

