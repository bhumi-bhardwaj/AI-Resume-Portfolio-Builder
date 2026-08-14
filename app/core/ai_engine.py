"""
AI Engine - Core intelligence for generating resumes, cover letters, and portfolios
Supports Google Gemini (google-genai SDK) and OpenAI GPT models
"""
import os
import json
import re
from typing import Optional, Dict, Any, List
from dotenv import load_dotenv

load_dotenv()

# ─── Try importing AI libraries ───────────────────────────────────────────────
try:
    from google import genai as google_genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False


class AIEngine:
    """
    Multi-model AI engine supporting Gemini and GPT for content generation.
    Falls back gracefully if API keys are not configured.
    """

    def __init__(self):
        self.gemini_client = None
        self.openai_client = None
        self._init_gemini()
        self._init_openai()

    def _init_gemini(self):
        api_key = os.getenv("GOOGLE_API_KEY", "")
        if GEMINI_AVAILABLE and api_key and api_key != "your_google_gemini_api_key_here":
            try:
                self.gemini_client = google_genai.Client(api_key=api_key)
            except Exception as e:
                print(f"Gemini init error: {e}")

    def _init_openai(self):
        api_key = os.getenv("OPENAI_API_KEY", "")
        if OPENAI_AVAILABLE and api_key and api_key != "your_openai_api_key_here":
            try:
                self.openai_client = OpenAI(api_key=api_key)
            except Exception:
                pass

    @property
    def is_ai_available(self) -> bool:
        return self.gemini_client is not None or self.openai_client is not None

    # backward compat alias
    @property
    def gemini_model(self):
        return self.gemini_client

    def _call_ai(self, prompt: str) -> str:
        """Call the best available AI model."""
        if self.gemini_client:
            try:
                response = self.gemini_client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=prompt,
                )
                return response.text
            except Exception as e:
                print(f"Gemini error: {e}")

        if self.openai_client:
            try:
                response = self.openai_client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=2000,
                    temperature=0.7,
                )
                return response.choices[0].message.content
            except Exception as e:
                print(f"OpenAI error: {e}")

        return None

    # ─── Resume Generation ────────────────────────────────────────────────────

    def generate_resume_summary(self, student_data: Dict[str, Any]) -> str:
        """Generate a compelling professional summary for the resume."""
        name = student_data.get("name", "the student")
        degree = student_data.get("degree", "")
        skills = ", ".join(student_data.get("skills", [])[:8])
        experience = student_data.get("experience", [])
        target_role = student_data.get("target_role", "software developer")

        exp_text = ""
        if experience:
            exp_text = f" with experience in {experience[0].get('title', '')} at {experience[0].get('company', '')}"

        prompt = f"""Write a professional resume summary for a student with the following details:
Name: {name}
Degree: {degree}
Key Skills: {skills}
Experience: {exp_text}
Target Role: {target_role}

Write a compelling 3-4 sentence professional summary that highlights strengths, skills, and career goals.
Be specific, use action words, and make it ATS-friendly. Return ONLY the summary text, no labels."""

        result = self._call_ai(prompt)
        if result:
            return result.strip()

        # Fallback template
        return self._fallback_summary(student_data)

    def _fallback_summary(self, data: Dict) -> str:
        name = data.get("name", "Student")
        degree = data.get("degree", "Computer Science")
        skills = data.get("skills", ["Python", "JavaScript"])[:3]
        target = data.get("target_role", "Software Developer")
        return (
            f"Motivated and detail-oriented {degree} student with a strong foundation in "
            f"{', '.join(skills)}. Passionate about building innovative solutions and eager to contribute "
            f"to a dynamic team as a {target}. Demonstrated ability to learn quickly, work collaboratively, "
            f"and deliver high-quality results in fast-paced environments."
        )

    def enhance_experience_bullet(self, bullet: str, role: str = "") -> str:
        """Enhance a single experience bullet point with stronger action verbs and metrics."""
        prompt = f"""Enhance this resume bullet point to be more impactful with strong action verbs and quantifiable metrics:
Role: {role}
Original: {bullet}

Rewrite it to start with a strong action verb, include metrics where possible, and highlight impact.
Return ONLY the enhanced bullet point, nothing else."""

        result = self._call_ai(prompt)
        if result:
            return result.strip().lstrip("•-").strip()
        return bullet

    def generate_skills_suggestions(self, current_skills: List[str], target_role: str) -> List[str]:
        """Suggest additional relevant skills based on target role."""
        prompt = f"""Given these current skills: {', '.join(current_skills)}
And target role: {target_role}

Suggest 8 additional relevant technical and soft skills that would strengthen this candidate's profile.
Return ONLY a JSON array of skill strings, nothing else. Example: ["Skill1", "Skill2"]"""

        result = self._call_ai(prompt)
        if result:
            try:
                # Extract JSON array from response
                match = re.search(r'\[.*?\]', result, re.DOTALL)
                if match:
                    return json.loads(match.group())
            except Exception:
                pass

        # Fallback suggestions based on role
        return self._fallback_skill_suggestions(target_role)

    def _fallback_skill_suggestions(self, role: str) -> List[str]:
        role_lower = role.lower()
        if any(x in role_lower for x in ["developer", "engineer", "programmer"]):
            return ["Git & Version Control", "REST APIs", "Docker", "Agile/Scrum", "Problem Solving", "Code Review", "CI/CD", "Unit Testing"]
        elif "data" in role_lower:
            return ["SQL", "Tableau", "Power BI", "Statistical Analysis", "Data Visualization", "NumPy", "Pandas", "Machine Learning"]
        elif "design" in role_lower:
            return ["Figma", "Adobe XD", "UI/UX Principles", "Prototyping", "Wireframing", "Color Theory", "Typography", "User Research"]
        else:
            return ["Communication", "Leadership", "Problem Solving", "Team Collaboration", "Time Management", "Critical Thinking", "Adaptability", "Project Management"]

    # ─── Cover Letter Generation ───────────────────────────────────────────────

    def generate_cover_letter(self, student_data: Dict[str, Any], job_data: Dict[str, Any]) -> str:
        """Generate a personalized cover letter."""
        name = student_data.get("name", "Student")
        degree = student_data.get("degree", "")
        skills = ", ".join(student_data.get("skills", [])[:6])
        university = student_data.get("university", "")
        experience = student_data.get("experience", [])

        company = job_data.get("company", "the company")
        job_title = job_data.get("title", "the position")
        job_description = job_data.get("description", "")

        exp_summary = ""
        if experience:
            exp_items = [f"{e.get('title', '')} at {e.get('company', '')}" for e in experience[:2]]
            exp_summary = f"Previous experience: {'; '.join(exp_items)}"

        prompt = f"""Write a professional cover letter for:

Applicant: {name}
University: {university}
Degree: {degree}
Skills: {skills}
{exp_summary}

Job: {job_title} at {company}
Job Description: {job_description[:500] if job_description else 'Not provided'}

Write a compelling 3-paragraph cover letter:
1. Opening: Hook + express interest in the specific role
2. Body: Match skills/experience to role requirements with specific examples
3. Closing: Call to action and enthusiasm

Use a professional but personable tone. Return ONLY the cover letter body (no "Dear Hiring Manager" or signature needed)."""

        result = self._call_ai(prompt)
        if result:
            return result.strip()

        return self._fallback_cover_letter(student_data, job_data)

    def _fallback_cover_letter(self, student_data: Dict, job_data: Dict) -> str:
        name = student_data.get("name", "Student")
        degree = student_data.get("degree", "Computer Science")
        skills = student_data.get("skills", ["Python"])[:3]
        company = job_data.get("company", "your company")
        title = job_data.get("title", "the position")

        return f"""I am writing to express my strong interest in the {title} role at {company}. As a passionate {degree} student with hands-on experience in {', '.join(skills)}, I am confident in my ability to make a meaningful contribution to your team.

Throughout my academic journey, I have developed strong technical and problem-solving skills, working on projects that required creativity, precision, and collaboration. My experience has equipped me with the ability to adapt quickly to new technologies and deliver results in fast-paced environments. I am particularly drawn to {company}'s innovative approach and commitment to excellence.

I am excited about the opportunity to bring my skills and enthusiasm to {company}. I would welcome the chance to discuss how my background aligns with your team's goals. Thank you for considering my application — I look forward to the possibility of contributing to your organization."""

    # ─── Portfolio Generation ──────────────────────────────────────────────────

    def generate_project_description(self, project: Dict[str, Any]) -> str:
        """Generate an enhanced project description for portfolio."""
        name = project.get("name", "Project")
        tech = ", ".join(project.get("technologies", []))
        brief = project.get("description", "")
        role = project.get("role", "Developer")

        prompt = f"""Enhance this project description for a student portfolio:
Project: {name}
Technologies: {tech}
Role: {role}
Brief: {brief}

Write a 2-3 sentence compelling project description that explains:
1. What problem it solves
2. Key technical implementation details
3. Impact or results

Make it concise, impressive, and highlight technical depth. Return ONLY the description."""

        result = self._call_ai(prompt)
        if result:
            return result.strip()

        return brief or f"Built {name} using {tech}, demonstrating proficiency in modern development practices and problem-solving skills."

    def generate_portfolio_bio(self, student_data: Dict[str, Any]) -> str:
        """Generate a portfolio bio/about section."""
        name = student_data.get("name", "Student")
        degree = student_data.get("degree", "")
        university = student_data.get("university", "")
        skills = ", ".join(student_data.get("skills", [])[:8])
        interests = student_data.get("interests", "technology and innovation")

        prompt = f"""Write a professional portfolio bio for a student:
Name: {name}
Degree: {degree} at {university}
Core Skills: {skills}
Interests: {interests}

Write a 2-3 paragraph engaging portfolio bio that:
1. Introduces who they are and their passion
2. Highlights key technical skills and achievements
3. States their goals and what they're looking for

Make it personal, professional, and inspiring. Return ONLY the bio text."""

        result = self._call_ai(prompt)
        if result:
            return result.strip()

        return (
            f"Hi! I'm {name}, a passionate {degree} student at {university}. "
            f"I love building innovative solutions using {skills[:50]}. "
            f"I'm always eager to learn new technologies and take on challenging projects that make a real difference."
        )

    def analyze_resume_score(self, student_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze and score the resume for ATS compatibility and quality."""
        skills_count = len(student_data.get("skills", []))
        exp_count = len(student_data.get("experience", []))
        projects_count = len(student_data.get("projects", []))
        education = student_data.get("education", {})
        has_summary = bool(student_data.get("summary", ""))
        has_certifications = bool(student_data.get("certifications", []))

        # Score calculation
        score = 0
        feedback = []
        improvements = []

        # Skills (25 points)
        if skills_count >= 10:
            score += 25
            feedback.append("✅ Strong skills section with diverse technical skills")
        elif skills_count >= 5:
            score += 15
            feedback.append("⚠️ Good skills section, consider adding more")
            improvements.append("Add more relevant technical skills (target: 10+)")
        else:
            score += 5
            improvements.append("Add more skills — aim for at least 10 relevant skills")

        # Experience (25 points)
        if exp_count >= 2:
            score += 25
            feedback.append("✅ Well-rounded work experience")
        elif exp_count == 1:
            score += 15
            feedback.append("⚠️ Some experience — more would strengthen your profile")
            improvements.append("Add internships, part-time jobs, or volunteer work")
        else:
            score += 0
            improvements.append("Add work experience, internships, or volunteer positions")

        # Projects (20 points)
        if projects_count >= 3:
            score += 20
            feedback.append("✅ Impressive project portfolio")
        elif projects_count >= 1:
            score += 12
            improvements.append("Showcase more projects — aim for 3-5 strong projects")
        else:
            score += 0
            improvements.append("Add projects to demonstrate your practical skills")

        # Education (15 points)
        if education:
            score += 15
            feedback.append("✅ Education section complete")
        else:
            improvements.append("Complete your education section")

        # Summary (10 points)
        if has_summary:
            score += 10
            feedback.append("✅ Professional summary included")
        else:
            improvements.append("Add a professional summary to make a strong first impression")

        # Certifications (5 points)
        if has_certifications:
            score += 5
            feedback.append("✅ Certifications add credibility")
        else:
            improvements.append("Consider adding relevant certifications (AWS, Google, etc.)")

        return {
            "score": score,
            "grade": "A" if score >= 85 else "B" if score >= 70 else "C" if score >= 55 else "D",
            "feedback": feedback,
            "improvements": improvements,
            "ats_compatible": score >= 70,
        }


# Singleton instance
ai_engine = AIEngine()
