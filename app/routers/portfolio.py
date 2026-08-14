"""
Portfolio Router - Generate beautiful portfolio websites
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from app.core.models import PortfolioRequest, PortfolioResponse
from app.core.ai_engine import ai_engine
from app.services.portfolio_generator import PortfolioGenerator

router = APIRouter()
generator = PortfolioGenerator()


@router.post("/generate")
async def generate_portfolio(request: PortfolioRequest):
    """Generate a complete portfolio website."""
    try:
        student = request.student

        # Generate enhanced project descriptions
        enhanced_projects = []
        for proj in student.projects:
            p = proj.model_dump()
            if ai_engine.is_ai_available and not p.get("description"):
                p["description"] = ai_engine.generate_project_description(p)
            enhanced_projects.append(p)

        # Generate bio
        if ai_engine.is_ai_available:
            bio = ai_engine.generate_portfolio_bio(student.model_dump())
        else:
            bio = f"Hi! I'm {student.name}, a passionate {student.degree} student. I love building innovative solutions."

        # Generate portfolio HTML
        html = generator.generate(student, enhanced_projects, bio, request.theme)

        return {
            "success": True,
            "html": html,
            "bio": bio,
            "sections": ["hero", "about", "skills", "projects", "experience", "certifications", "contact"],
            "ai_enhanced": ai_engine.is_ai_available,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
