"""
Resume Router - Generate AI-powered resumes
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from app.core.models import ResumeRequest, ResumeResponse
from app.core.ai_engine import ai_engine
from app.services.resume_generator import ResumeGenerator

router = APIRouter()
generator = ResumeGenerator()


@router.post("/generate", response_model=ResumeResponse)
async def generate_resume(request: ResumeRequest):
    """Generate a complete AI-powered resume."""
    try:
        student = request.student

        # AI Enhancement
        ai_summary = ""
        ai_enhanced = False
        if request.enhance_with_ai and ai_engine.is_ai_available:
            ai_summary = ai_engine.generate_resume_summary(student.model_dump())
            ai_enhanced = True
        else:
            ai_summary = ai_engine._fallback_summary(student.model_dump())

        if not student.summary:
            student.summary = ai_summary

        # Generate HTML
        html = generator.generate(student, request.template)

        # Score the resume
        score = ai_engine.analyze_resume_score(student.model_dump())

        return ResumeResponse(
            success=True,
            html=html,
            summary=ai_summary,
            score=score,
            ai_enhanced=ai_enhanced,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/score")
async def score_resume(request: ResumeRequest):
    """Score and analyze a resume for ATS compatibility."""
    try:
        score = ai_engine.analyze_resume_score(request.student.model_dump())
        return {"success": True, **score}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/enhance-bullets")
async def enhance_bullets(bullets: list[str], role: str = ""):
    """Enhance resume bullet points using AI."""
    try:
        enhanced = []
        for bullet in bullets:
            if ai_engine.is_ai_available:
                enhanced.append(ai_engine.enhance_experience_bullet(bullet, role))
            else:
                enhanced.append(bullet)
        return {"success": True, "enhanced_bullets": enhanced, "ai_used": ai_engine.is_ai_available}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
