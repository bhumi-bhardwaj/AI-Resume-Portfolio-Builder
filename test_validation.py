"""
Full validation test for AI Resume & Portfolio Builder
"""
import sys

print('=== AI Resume & Portfolio Builder — Validation ===')

# 1. Core imports
from app.core.config import settings
from app.core.ai_engine import ai_engine
from app.core.models import StudentProfile, ResumeRequest, CoverLetterRequest, PortfolioRequest, JobInfo
print('1. Core imports OK')

# 2. Services
from app.services.resume_generator import ResumeGenerator
from app.services.cover_letter_generator import CoverLetterGenerator
from app.services.portfolio_generator import PortfolioGenerator
print('2. Service imports OK')

# 3. Routers
from app.routers import resume, cover_letter, portfolio, ai_enhance, pdf_export
print('3. Router imports OK')

# 4. Main app
import main
print('4. Main app import OK')

# 5. Data models
s = StudentProfile(
    name='Priya Sharma',
    email='priya@test.com',
    skills=['Python','React','FastAPI','Docker','AWS','MongoDB','Git','TypeScript','Node.js','Redis'],
    target_role='Full Stack Developer',
    degree='B.Tech Computer Science',
    university='IIT Bangalore',
    graduation_year='2025',
)
print('5. StudentProfile model OK')

# 6. Resume generation - all 4 templates
rg = ResumeGenerator()
for tpl in ['modern', 'classic', 'creative', 'minimal']:
    html = rg.generate(s, tpl)
    assert len(html) > 500, f'Template {tpl} output too short'
    print(f'6. Resume template [{tpl}] OK - {len(html)} chars')

# 7. Cover letter - all 3 tones
clg = CoverLetterGenerator()
job = JobInfo(title='Software Engineer', company='Google', location='Hyderabad')
body = ai_engine._fallback_cover_letter(s.model_dump(), job.model_dump())
for tone in ['professional', 'enthusiastic', 'formal']:
    cl_html = clg.generate(s, job, body, tone)
    assert len(cl_html) > 500
    print(f'7. Cover letter tone [{tone}] OK - {len(cl_html)} chars')

# 8. Portfolio - all 4 themes
pg = PortfolioGenerator()
for theme in ['modern', 'dark', 'creative', 'minimal']:
    p_html = pg.generate(s, [], 'Great developer', theme)
    assert len(p_html) > 3000
    print(f'8. Portfolio theme [{theme}] OK - {len(p_html)} chars')

# 9. Resume scoring
score = ai_engine.analyze_resume_score(s.model_dump())
print(f'9. Resume scoring OK - Score: {score["score"]}/100, Grade: {score["grade"]}')

# 10. Fallback AI functions
summary = ai_engine._fallback_summary(s.model_dump())
assert len(summary) > 50
print(f'10. AI fallback summary OK - {len(summary)} chars')

skills = ai_engine._fallback_skill_suggestions('Full Stack Developer')
assert len(skills) >= 5
print(f'11. AI skill suggestions OK - {len(skills)} suggestions')

print()
print('=== ALL VALIDATION TESTS PASSED ===')
print(f'App: {settings.APP_NAME} v{settings.APP_VERSION}')
ai_status = "Ready" if ai_engine.is_ai_available else "Offline (configure .env)"
print(f'AI Status: {ai_status}')
