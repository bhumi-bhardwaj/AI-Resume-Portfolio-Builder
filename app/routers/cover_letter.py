"""
Cover Letter Router - Generate personalized AI cover letters
"""
from fastapi import APIRouter, HTTPException
from app.core.models import CoverLetterRequest, CoverLetterResponse
from app.core.ai_engine import ai_engine
from app.services.cover_letter_generator import CoverLetterGenerator

router = APIRouter()
generator = CoverLetterGenerator()


@router.post("/generate", response_model=CoverLetterResponse)
async def generate_cover_letter(request: CoverLetterRequest):
    """Generate a personalized AI cover letter."""
    try:
        student = request.student
        job = request.job

        # Generate content with AI
        if ai_engine.is_ai_available:
            cover_text = ai_engine.generate_cover_letter(student.model_dump(), job.model_dump())
        else:
            cover_text = ai_engine._fallback_cover_letter(student.model_dump(), job.model_dump())

        # Generate HTML
        html = generator.generate(student, job, cover_text, request.tone)
        word_count = len(cover_text.split())

        return CoverLetterResponse(
            success=True,
            html=html,
            text=cover_text,
            word_count=word_count,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
