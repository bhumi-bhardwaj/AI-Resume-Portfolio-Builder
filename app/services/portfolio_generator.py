"""
Portfolio HTML Generator Service — Full single-page portfolio website
"""
from typing import List, Dict, Any
from app.core.models import StudentProfile


THEME_CONFIGS = {
    "modern": {
        "primary": "#1e40af", "accent": "#3b82f6", "bg": "#0f172a",
        "surface": "#1e293b", "card": "#334155", "text": "#e2e8f0", "muted": "#94a3b8",
    },
    "dark": {
        "primary": "#7c3aed", "accent": "#a78bfa", "bg": "#09090b",
        "surface": "#18181b", "card": "#27272a", "text": "#f4f4f5", "muted": "#a1a1aa",
    },
    "creative": {
        "primary": "#0f766e", "accent": "#14b8a6", "bg": "#0c1a17",
        "surface": "#134e4a", "card": "#1a3a38", "text": "#f0fdfa", "muted": "#5eead4",
    },
    "minimal": {
        "primary": "#111827", "accent": "#374151", "bg": "#ffffff",
        "surface": "#f9fafb", "card": "#ffffff", "text": "#111827", "muted": "#6b7280",
    },
}


class PortfolioGenerator:

    def generate(self, student: StudentProfile, projects: List[Dict], bio: str, theme: str = "modern") -> str:
        t = THEME_CONFIGS.get(theme, THEME_CONFIGS["modern"])
        is_dark = theme != "minimal"

        skills_html = self._build_skills(student, t)
        projects_html = self._build_projects(projects, t)
        experience_html = self._build_experience(student, t)
        certifications_html = self._build_certifications(student, t)
        nav_html = self._build_nav(student, t, is_dark)

        social_links = self._build_social(student, t)
        contact_html = self._build_contact(student, t)

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{student.name} — Portfolio</title>
  <style>
    :root {{
      --primary: {t['primary']};
      --accent: {t['accent']};
      --bg: {t['bg']};
      --surface: {t['surface']};
      --card: {t['card']};
      --text: {t['text']};
      --muted: {t['muted']};
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; scroll-behavior: smooth; }}
    body {{ font-family: -apple-system,'Segoe UI',system-ui,sans-serif; background: var(--bg); color: var(--text); line-height: 1.6; }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ opacity: 0.8; }}
    .section {{ padding: 80px 0; }}
    .container {{ max-width: 1100px; margin: 0 auto; padding: 0 24px; }}
    .section-title {{ font-size: 2em; font-weight: 800; margin-bottom: 8px; }}
    .section-sub {{ color: var(--muted); margin-bottom: 48px; font-size: 1.05em; }}
    .skill-badge {{ display: inline-block; background: var(--surface); border: 1px solid var(--accent)30; color: var(--text);
                    padding: 6px 16px; border-radius: 24px; font-size: 0.85em; font-weight: 600; margin: 4px 3px;
                    transition: transform 0.2s; cursor: default; }}
    .skill-badge:hover {{ transform: translateY(-2px); background: var(--accent)20; }}
    .card {{ background: var(--card); border-radius: 12px; padding: 28px; border: 1px solid var(--accent)15;
             transition: transform 0.3s, box-shadow 0.3s; }}
    .card:hover {{ transform: translateY(-4px); box-shadow: 0 16px 40px rgba(0,0,0,0.2); }}
    .grid-3 {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 24px; }}
    .grid-2 {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(380px, 1fr)); gap: 24px; }}
    .tag {{ display: inline-block; background: var(--accent)20; color: var(--accent); border-radius: 4px;
            padding: 2px 10px; font-size: 0.78em; font-weight: 600; margin: 2px 2px; }}
    .btn {{ display: inline-block; padding: 10px 22px; border-radius: 8px; font-weight: 600; font-size: 0.88em;
            cursor: pointer; transition: all 0.2s; border: 2px solid transparent; }}
    .btn-primary {{ background: var(--accent); color: white; }}
    .btn-primary:hover {{ transform: translateY(-2px); box-shadow: 0 8px 20px var(--accent)40; }}
    .btn-outline {{ background: transparent; border-color: var(--accent); color: var(--accent); }}
    .btn-outline:hover {{ background: var(--accent); color: white; }}
    .fade-in {{ animation: fadeIn 0.6s ease-out; }}
    @keyframes fadeIn {{ from {{ opacity:0; transform:translateY(20px); }} to {{ opacity:1; transform:translateY(0); }} }}
    @media(max-width:768px) {{
      .section {{ padding: 50px 0; }}
      .section-title {{ font-size: 1.5em; }}
      .grid-3, .grid-2 {{ grid-template-columns: 1fr; }}
      nav .nav-links {{ display: none; }}
    }}
    .progress-bar {{ background: var(--surface); border-radius: 4px; height: 6px; margin-top: 4px; overflow: hidden; }}
    .progress-fill {{ height: 100%; background: linear-gradient(90deg,var(--primary),var(--accent)); border-radius: 4px; }}
    .timeline-item {{ position: relative; padding-left: 28px; margin-bottom: 28px; }}
    .timeline-item::before {{ content:''; position:absolute; left:0; top:6px; width:12px; height:12px;
                               background:var(--accent); border-radius:50%; }}
    .timeline-item::after {{ content:''; position:absolute; left:5px; top:18px; width:2px;
                              height:calc(100% + 8px); background:var(--accent)30; }}
    .timeline-item:last-child::after {{ display:none; }}
    #hero {{ min-height:100vh; display:flex; align-items:center; position:relative; overflow:hidden; }}
    #hero::before {{ content:''; position:absolute; inset:0;
      background: radial-gradient(ellipse at top left, var(--accent)25 0%, transparent 60%),
                  radial-gradient(ellipse at bottom right, var(--primary)20 0%, transparent 60%); }}
    .hero-content {{ position:relative; z-index:1; }}
    .avatar {{ width:100px; height:100px; background:linear-gradient(135deg,var(--primary),var(--accent));
               border-radius:50%; display:flex; align-items:center; justify-content:center;
               font-size:2.5em; font-weight:800; color:white; margin-bottom:24px; }}
    .typing-name {{ font-size:3.2em; font-weight:900; line-height:1.1;
                    background: linear-gradient(135deg,var(--text),var(--accent));
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent; background-clip:text; }}
    nav {{ position:fixed; top:0; left:0; right:0; z-index:1000;
           background:var(--bg)ee; backdrop-filter:blur(12px);
           border-bottom:1px solid var(--accent)20; padding:14px 24px; }}
    .nav-inner {{ max-width:1100px; margin:0 auto; display:flex; align-items:center; justify-content:space-between; }}
    .nav-logo {{ font-weight:800; font-size:1.1em; color:var(--accent); }}
    .nav-links {{ display:flex; gap:28px; }}
    .nav-links a {{ color:var(--muted); font-size:0.9em; font-weight:500; transition:color 0.2s; }}
    .nav-links a:hover {{ color:var(--accent); }}
    .contact-form input, .contact-form textarea {{
      width:100%; background:var(--surface); border:1px solid var(--accent)30; border-radius:8px;
      padding:12px 16px; color:var(--text); font-size:0.9em; margin-bottom:16px;
      font-family:inherit; outline:none; transition:border-color 0.2s; }}
    .contact-form input:focus, .contact-form textarea:focus {{ border-color:var(--accent); }}
    .cert-badge {{ background:var(--surface); border:1px solid var(--accent)30; border-radius:8px;
                   padding:14px 18px; display:flex; align-items:center; gap:14px; }}
    .stats-grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(160px,1fr)); gap:20px; margin-bottom:48px; }}
    .stat-card {{ background:var(--surface); border-radius:10px; padding:20px; text-align:center; border:1px solid var(--accent)15; }}
    .stat-num {{ font-size:2em; font-weight:900; color:var(--accent); }}
    .stat-label {{ font-size:0.82em; color:var(--muted); margin-top:4px; }}
  </style>
</head>
<body>

{nav_html}

<!-- ── HERO ── -->
<section id="hero">
  <div class="container hero-content fade-in">
    <div class="avatar">{student.name[0].upper()}</div>
    <p style="color:var(--accent);font-weight:700;font-size:0.95em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">
      👋 Hello, I'm
    </p>
    <h1 class="typing-name">{student.name}</h1>
    <p style="font-size:1.3em;color:var(--muted);margin:16px 0 8px;font-weight:600;">{student.target_role}</p>
    <p style="color:var(--muted);margin-bottom:8px;font-size:0.95em;">
      {student.degree}{(' · ' + student.university) if student.university else ''}{(' · Class of ' + student.graduation_year) if student.graduation_year else ''}
    </p>
    <p style="color:var(--muted);margin-bottom:32px;font-size:0.9em;">📍 {student.location}</p>
    <div style="display:flex;flex-wrap:wrap;gap:12px;">
      <a href="#projects" class="btn btn-primary">View My Work</a>
      <a href="#contact" class="btn btn-outline">Get In Touch</a>
      {social_links}
    </div>
  </div>
</section>

<!-- ── ABOUT ── -->
<section id="about" class="section" style="background:var(--surface);">
  <div class="container">
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center;">
      <div class="fade-in">
        <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">About Me</p>
        <h2 class="section-title">Who I Am</h2>
        <div style="height:3px;width:50px;background:linear-gradient(90deg,var(--primary),var(--accent));border-radius:2px;margin-bottom:24px;"></div>
        <p style="color:var(--muted);line-height:1.9;font-size:0.97em;">{bio}</p>
      </div>
      <div>
        <div class="stats-grid">
          <div class="stat-card"><div class="stat-num">{len(student.skills)}+</div><div class="stat-label">Technologies</div></div>
          <div class="stat-card"><div class="stat-num">{len(student.projects)}+</div><div class="stat-label">Projects</div></div>
          <div class="stat-card"><div class="stat-num">{len(student.experience)}+</div><div class="stat-label">Experiences</div></div>
          <div class="stat-card"><div class="stat-num">{len(student.certifications)}+</div><div class="stat-label">Certifications</div></div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ── SKILLS ── -->
<section id="skills" class="section">
  <div class="container">
    <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">What I Know</p>
    <h2 class="section-title">Skills & Technologies</h2>
    <p class="section-sub">Technologies and tools I work with</p>
    {skills_html}
  </div>
</section>

<!-- ── PROJECTS ── -->
<section id="projects" class="section" style="background:var(--surface);">
  <div class="container">
    <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">My Work</p>
    <h2 class="section-title">Featured Projects</h2>
    <p class="section-sub">Things I've built and shipped</p>
    <div class="grid-3">{projects_html}</div>
  </div>
</section>

<!-- ── EXPERIENCE ── -->
{experience_html}

<!-- ── CERTIFICATIONS ── -->
{certifications_html}

<!-- ── CONTACT ── -->
<section id="contact" class="section" style="background:var(--surface);">
  <div class="container">
    <div style="text-align:center;max-width:600px;margin:0 auto 48px;">
      <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">Get In Touch</p>
      <h2 class="section-title">Let's Connect</h2>
      <p class="section-sub">Open to internships, collaborations, and opportunities</p>
    </div>
    {contact_html}
  </div>
</section>

<!-- ── FOOTER ── -->
<footer style="background:var(--bg);padding:28px;text-align:center;border-top:1px solid var(--accent)15;">
  <p style="color:var(--muted);font-size:0.85em;">
    Built by <strong style="color:var(--accent);">{student.name}</strong> · 
    Powered by <strong>AI Resume & Portfolio Builder</strong>
  </p>
</footer>

<script>
  // Smooth active nav highlighting
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-links a');
  window.addEventListener('scroll', () => {{
    let current = '';
    sections.forEach(s => {{ if (window.scrollY >= s.offsetTop - 80) current = s.id; }});
    navLinks.forEach(a => {{
      a.style.color = a.getAttribute('href') === '#'+current ? 'var(--accent)' : 'var(--muted)';
    }});
  }});
</script>
</body>
</html>"""

    def _build_nav(self, student: StudentProfile, t: dict, is_dark: bool) -> str:
        return f"""<nav>
  <div class="nav-inner">
    <span class="nav-logo">{student.name.split()[0]}.dev</span>
    <div class="nav-links">
      <a href="#about">About</a>
      <a href="#skills">Skills</a>
      <a href="#projects">Projects</a>
      {'<a href="#experience">Experience</a>' if student.experience else ''}
      <a href="#contact">Contact</a>
    </div>
    <a href="#contact" class="btn btn-primary" style="font-size:0.82em;padding:8px 18px;">Hire Me</a>
  </div>
</nav>"""

    def _build_skills(self, student: StudentProfile, t: dict) -> str:
        badges = "".join(f'<span class="skill-badge">{sk}</span>' for sk in student.skills)
        lang_badges = ""
        if student.languages:
            lang_badges = (
                f'<div style="margin-top:20px;">'
                f'<p style="color:var(--muted);font-size:0.85em;text-transform:uppercase;letter-spacing:1px;margin-bottom:12px;">Languages</p>'
                + "".join(f'<span class="skill-badge" style="border-color:var(--primary)40;">{l}</span>' for l in student.languages)
                + '</div>'
            )
        return f'<div class="fade-in">{badges}{lang_badges}</div>'

    def _build_projects(self, projects: List[Dict], t: dict) -> str:
        if not projects:
            return '<p style="color:var(--muted);text-align:center;grid-column:1/-1;">No projects added yet</p>'

        cards = ""
        for proj in projects:
            techs = "".join(f'<span class="tag">{tech}</span>' for tech in proj.get("technologies", []))
            links = ""
            if proj.get("github_url"):
                links += f'<a href="{proj["github_url"]}" class="btn btn-outline" style="font-size:0.78em;padding:6px 14px;">GitHub</a>'
            if proj.get("live_url"):
                links += f'<a href="{proj["live_url"]}" class="btn btn-primary" style="font-size:0.78em;padding:6px 14px;margin-left:8px;">Live ↗</a>'

            cards += f"""<div class="card fade-in">
  <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;">
    <div style="width:42px;height:42px;background:linear-gradient(135deg,var(--primary),var(--accent));
                border-radius:10px;display:flex;align-items:center;justify-content:center;
                font-size:1.2em;font-weight:800;color:white;">{proj.get("name","P")[0].upper()}</div>
    <div>{links}</div>
  </div>
  <h3 style="font-size:1.05em;font-weight:700;margin-bottom:8px;color:var(--text);">{proj.get("name","Project")}</h3>
  <p style="color:var(--muted);font-size:0.88em;line-height:1.6;margin-bottom:14px;">{proj.get("description","")}</p>
  <div>{techs}</div>
</div>"""
        return cards

    def _build_experience(self, student: StudentProfile, t: dict) -> str:
        if not student.experience:
            return ""

        items = ""
        for exp in student.experience:
            bullets = "".join(f'<li style="color:var(--muted);font-size:0.88em;margin-bottom:4px;">{b}</li>' for b in (exp.description or []))
            date = f"{exp.start_date} – {'Present' if exp.current else exp.end_date}"
            items += f"""<div class="timeline-item">
  <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:4px;margin-bottom:4px;">
    <div>
      <h3 style="font-size:1.0em;font-weight:700;color:var(--text);">{exp.title}</h3>
      <p style="color:var(--accent);font-size:0.88em;font-weight:600;">{exp.company}{' · ' + exp.location if exp.location else ''}</p>
    </div>
    <span style="background:var(--surface);color:var(--muted);padding:3px 10px;border-radius:10px;font-size:0.8em;">{date}</span>
  </div>
  {'<ul style="padding-left:16px;margin-top:8px;">' + bullets + '</ul>' if bullets else ''}
</div>"""

        return f"""<section id="experience" class="section">
  <div class="container">
    <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">Journey</p>
    <h2 class="section-title">Work Experience</h2>
    <p class="section-sub">Where I've worked and what I've done</p>
    <div style="max-width:700px;">{items}</div>
  </div>
</section>"""

    def _build_certifications(self, student: StudentProfile, t: dict) -> str:
        if not student.certifications:
            return ""

        certs = "".join(f"""<div class="cert-badge">
  <div style="width:40px;height:40px;background:linear-gradient(135deg,var(--primary),var(--accent));
              border-radius:8px;display:flex;align-items:center;justify-content:center;
              font-size:1.2em;flex-shrink:0;">🏆</div>
  <div>
    <p style="font-weight:700;font-size:0.9em;color:var(--text);">{cert.name}</p>
    <p style="color:var(--muted);font-size:0.8em;">{cert.issuer} · {cert.date}</p>
  </div>
</div>""" for cert in student.certifications)

        return f"""<section id="certifications" class="section" style="background:var(--surface);">
  <div class="container">
    <p style="color:var(--accent);font-weight:700;font-size:0.85em;letter-spacing:2px;text-transform:uppercase;margin-bottom:12px;">Credentials</p>
    <h2 class="section-title">Certifications</h2>
    <p class="section-sub">Professional certifications and achievements</p>
    <div class="grid-2">{certs}</div>
  </div>
</section>"""

    def _build_social(self, student: StudentProfile, t: dict) -> str:
        links = ""
        if student.social:
            if student.social.github:
                links += f'<a href="{student.social.github}" class="btn btn-outline" style="font-size:0.82em;padding:8px 16px;">GitHub</a>'
            if student.social.linkedin:
                links += f'<a href="{student.social.linkedin}" class="btn btn-outline" style="font-size:0.82em;padding:8px 16px;">LinkedIn</a>'
        return links

    def _build_contact(self, student: StudentProfile, t: dict) -> str:
        info_items = ""
        if student.email:
            info_items += f'<p style="color:var(--muted);margin-bottom:10px;">✉️ <strong>{student.email}</strong></p>'
        if student.phone:
            info_items += f'<p style="color:var(--muted);margin-bottom:10px;">📱 <strong>{student.phone}</strong></p>'
        if student.location:
            info_items += f'<p style="color:var(--muted);margin-bottom:10px;">📍 <strong>{student.location}</strong></p>'

        return f"""<div style="display:grid;grid-template-columns:1fr 1fr;gap:40px;max-width:800px;margin:0 auto;">
  <div>
    <h3 style="font-size:1.1em;font-weight:700;margin-bottom:16px;">Contact Info</h3>
    {info_items}
    <div style="margin-top:20px;display:flex;gap:12px;flex-wrap:wrap;">
      {self._build_social(student, t)}
    </div>
  </div>
  <div class="contact-form">
    <h3 style="font-size:1.1em;font-weight:700;margin-bottom:16px;">Send a Message</h3>
    <input type="text" placeholder="Your Name">
    <input type="email" placeholder="Your Email">
    <textarea rows="4" placeholder="Your Message" style="resize:vertical;"></textarea>
    <button class="btn btn-primary" style="width:100%;">Send Message</button>
  </div>
</div>"""
