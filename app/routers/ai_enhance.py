"""
AI Enhancement Router - Real-time AI text enhancement endpoints
"""
from fastapi import APIRouter, HTTPException
from app.core.models import EnhanceRequest, SkillSuggestRequest
from app.core.ai_engine import ai_engine

router = APIRouter()


@router.post("/enhance")
async def enhance_text(request: EnhanceRequest):
    """Enhance any text with AI."""
    try:
        if not ai_engine.is_ai_available:
            return {
                "success": True,
                "enhanced": request.text,
                "ai_used": False,
                "message": "AI not configured — add API key to .env file",
            }

        if request.type == "bullet":
            enhanced = ai_engine.enhance_experience_bullet(request.text, request.context or "")
        elif request.type == "summary":
            enhanced = ai_engine.generate_resume_summary({"name": "", "skills": [], "target_role": request.context or "", "summary_hint": request.text})
        else:
            enhanced = request.text

        return {"success": True, "enhanced": enhanced, "ai_used": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/suggest-skills")
async def suggest_skills(request: SkillSuggestRequest):
    """Suggest relevant skills for a target role."""
    try:
        suggestions = ai_engine.generate_skills_suggestions(request.current_skills, request.target_role)
        return {"success": True, "suggestions": suggestions, "ai_used": ai_engine.is_ai_available}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/status")
async def ai_status():
    """Check AI service availability."""
    return {
        "gemini_available": ai_engine.gemini_model is not None,
        "openai_available": ai_engine.openai_client is not None,
        "any_ai_available": ai_engine.is_ai_available,
        "message": "AI ready" if ai_engine.is_ai_available else "Configure API keys in .env to enable AI features",
    }
