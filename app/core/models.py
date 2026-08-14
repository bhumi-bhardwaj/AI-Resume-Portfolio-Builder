"""
Pydantic Models for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# ─── Sub-models ───────────────────────────────────────────────────────────────

class Education(BaseModel):
    institution: str = ""
    degree: str = ""
    field: str = ""
    start_year: str = ""
    end_year: str = ""
    gpa: Optional[str] = None
    achievements: List[str] = []

class Experience(BaseModel):
    title: str = ""
    company: str = ""
    location: str = ""
    start_date: str = ""
    end_date: str = ""
    current: bool = False
    description: List[str] = []

class Project(BaseModel):
    name: str = ""
    description: str = ""
    technologies: List[str] = []
    role: str = "Developer"
    github_url: Optional[str] = None
    live_url: Optional[str] = None
    image_url: Optional[str] = None
    highlights: List[str] = []

class Certification(BaseModel):
    name: str = ""
    issuer: str = ""
    date: str = ""
    url: Optional[str] = None
    credential_id: Optional[str] = None

class SocialLinks(BaseModel):
    github: Optional[str] = None
    linkedin: Optional[str] = None
    portfolio: Optional[str] = None
    twitter: Optional[str] = None
    website: Optional[str] = None


# ─── Main Student Profile ─────────────────────────────────────────────────────

class StudentProfile(BaseModel):
    # Personal Info
    name: str = Field(..., min_length=2, max_length=100)
    email: str = ""
    phone: str = ""
    location: str = ""
    university: str = ""
    degree: str = ""
    graduation_year: str = ""
    gpa: Optional[str] = None

    # Professional
    target_role: str = ""
    summary: Optional[str] = None
    skills: List[str] = []
    languages: List[str] = []
    interests: str = ""

    # Sections
    education: List[Education] = []
    experience: List[Experience] = []
    projects: List[Project] = []
    certifications: List[Certification] = []
    social: Optional[SocialLinks] = None

    # Design Preferences
    template: str = "modern"  # modern | classic | creative | minimal
    color_scheme: str = "blue"  # blue | green | purple | dark | red

    class Config:
        json_schema_extra = {
            "example": {
                "name": "Priya Sharma",
                "email": "priya.sharma@email.com",
                "phone": "+91-9876543210",
                "location": "Bangalore, India",
                "university": "IIT Bangalore",
                "degree": "B.Tech Computer Science",
                "graduation_year": "2025",
                "target_role": "Full Stack Developer",
                "skills": ["Python", "React", "Node.js", "MongoDB", "AWS", "Docker"],
                "template": "modern",
                "color_scheme": "blue"
            }
        }


# ─── Job Info for Cover Letter ────────────────────────────────────────────────

class JobInfo(BaseModel):
    title: str = ""
    company: str = ""
    description: Optional[str] = None
    requirements: List[str] = []
    location: str = ""


# ─── Request Models ───────────────────────────────────────────────────────────

class ResumeRequest(BaseModel):
    student: StudentProfile
    enhance_with_ai: bool = True
    template: str = "modern"

class CoverLetterRequest(BaseModel):
    student: StudentProfile
    job: JobInfo
    tone: str = "professional"  # professional | enthusiastic | formal

class PortfolioRequest(BaseModel):
    student: StudentProfile
    theme: str = "modern"  # modern | dark | creative | minimal
    include_blog: bool = False

class EnhanceRequest(BaseModel):
    text: str
    type: str = "bullet"  # bullet | summary | bio | skill
    context: Optional[str] = None

class SkillSuggestRequest(BaseModel):
    current_skills: List[str]
    target_role: str


# ─── Response Models ──────────────────────────────────────────────────────────

class ResumeResponse(BaseModel):
    success: bool
    html: str
    summary: str
    score: Dict[str, Any]
    ai_enhanced: bool

class CoverLetterResponse(BaseModel):
    success: bool
    html: str
    text: str
    word_count: int

class PortfolioResponse(BaseModel):
    success: bool
    html: str
    sections: List[str]

class ScoreResponse(BaseModel):
    score: int
    grade: str
    feedback: List[str]
    improvements: List[str]
    ats_compatible: bool
