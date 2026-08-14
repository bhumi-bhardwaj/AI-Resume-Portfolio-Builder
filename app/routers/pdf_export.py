"""
PDF Export Router - Export resumes and cover letters as PDF
"""
import os
import io
import tempfile
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse, Response
from app.core.models import ResumeRequest, CoverLetterRequest
from app.core.ai_engine import ai_engine
from app.services.resume_generator import ResumeGenerator
from app.services.cover_letter_generator import CoverLetterGenerator

router = APIRouter()
resume_gen = ResumeGenerator()
cl_gen = CoverLetterGenerator()


def html_to_pdf_bytes(html_content: str) -> bytes:
    """Convert rendered HTML to PDF using Playwright Chromium."""
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)

            page = browser.new_page(
                viewport={"width": 1200, "height": 1600},
                device_scale_factor=1
            )

            page.set_content(
                html_content,
                wait_until="networkidle"
            )

            # Give fonts/images a moment to finish loading
            page.wait_for_timeout(500)

            pdf_bytes = page.pdf(
                format="A4",
                print_background=True,
                margin={
                    "top": "0",
                    "right": "0",
                    "bottom": "0",
                    "left": "0"
                }
            )

            browser.close()

            return pdf_bytes

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF generation failed: {str(e)}"
        )
@router.post("/resume/pdf")
async def export_resume_pdf(request: ResumeRequest):
    """Export resume as PDF."""
    try:
        student = request.student
        if not student.summary:
            student.summary = ai_engine._fallback_summary(student.model_dump())
        html = resume_gen.generate(student, request.template)
        pdf_bytes = html_to_pdf_bytes(html)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="{student.name.replace(" ","_")}_Resume.pdf"'},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/cover-letter/pdf")
async def export_cover_letter_pdf(request: CoverLetterRequest):
    """Export cover letter as PDF."""
    try:
        student = request.student
        job = request.job
        cover_text = ai_engine._fallback_cover_letter(student.model_dump(), job.model_dump())
        html = cl_gen.generate(student, job, cover_text, "professional")
        pdf_bytes = html_to_pdf_bytes(html)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="{student.name.replace(" ","_")}_CoverLetter.pdf"'},
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
