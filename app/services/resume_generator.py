"""
Resume HTML Generator Service
Produces styled HTML resume output for multiple templates
"""
from typing import Optional
from app.core.models import StudentProfile


# ─── Color Schemes ────────────────────────────────────────────────────────────
COLOR_SCHEMES = {
    "blue":   {"primary": "#1e40af", "accent": "#3b82f6", "light": "#eff6ff", "text": "#1e293b"},
    "green":  {"primary": "#065f46", "accent": "#10b981", "light": "#ecfdf5", "text": "#1e293b"},
    "purple": {"primary": "#5b21b6", "accent": "#7c3aed", "light": "#f5f3ff", "text": "#1e293b"},
    "dark":   {"primary": "#111827", "accent": "#374151", "light": "#f9fafb", "text": "#111827"},
    "red":    {"primary": "#991b1b", "accent": "#ef4444", "light": "#fef2f2", "text": "#1e293b"},
    "teal":   {"primary": "#0f766e", "accent": "#14b8a6", "light": "#f0fdfa", "text": "#1e293b"},
}


class ResumeGenerator:

    def generate(self, student: StudentProfile, template: str = "modern") -> str:
        colors = COLOR_SCHEMES.get(student.color_scheme, COLOR_SCHEMES["blue"])
        if template == "classic":
            return self._classic_template(student, colors)
        elif template == "creative":
            return self._creative_template(student, colors)
        elif template == "minimal":
            return self._minimal_template(student, colors)
        else:
            return self._modern_template(student, colors)

    # ─── Modern Template ───────────────────────────────────────────────────────
    def _modern_template(self, s: StudentProfile, c: dict) -> str:
        skills_html = "".join(
            f'<span style="background:{c["light"]};color:{c["primary"]};padding:4px 12px;'
            f'border-radius:20px;font-size:0.82em;font-weight:600;margin:3px 2px;display:inline-block;'
            f'border:1px solid {c["accent"]}20;">{sk}</span>'
            for sk in s.skills
        )

        experience_html = ""
        for exp in s.experience:
            bullets = "".join(
                f'<li style="margin-bottom:4px;color:#475569;font-size:0.9em;">{b}</li>'
                for b in (exp.description or [])
            )
            date_range = f"{exp.start_date} – {'Present' if exp.current else exp.end_date}"
            experience_html += f"""
            <div style="margin-bottom:20px;padding-bottom:16px;border-bottom:1px solid #f1f5f9;">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:4px;">
                <div>
                  <h3 style="margin:0;font-size:1.0em;font-weight:700;color:{c['primary']};">{exp.title}</h3>
                  <p style="margin:2px 0;color:#64748b;font-size:0.9em;font-weight:600;">{exp.company}{' · ' + exp.location if exp.location else ''}</p>
                </div>
                <span style="background:{c['light']};color:{c['primary']};padding:3px 10px;border-radius:12px;font-size:0.8em;font-weight:600;white-space:nowrap;">{date_range}</span>
              </div>
              {'<ul style="margin:8px 0 0 0;padding-left:18px;">' + bullets + '</ul>' if bullets else ''}
            </div>"""

        projects_html = ""
        for proj in s.projects:
            techs = "".join(
                f'<span style="background:#f8fafc;border:1px solid #e2e8f0;color:#475569;padding:2px 8px;border-radius:10px;font-size:0.78em;margin:2px 2px;">{t}</span>'
                for t in proj.technologies
            )
            links = ""
            if proj.github_url:
                links += f'<a href="{proj.github_url}" style="color:{c["accent"]};font-size:0.82em;margin-right:10px;text-decoration:none;">⬡ GitHub</a>'
            if proj.live_url:
                links += f'<a href="{proj.live_url}" style="color:{c["accent"]};font-size:0.82em;text-decoration:none;">↗ Live Demo</a>'

            projects_html += f"""
            <div style="margin-bottom:18px;padding:14px;background:#fafbff;border-radius:8px;border:1px solid #e8ecf6;">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:4px;">
                <h3 style="margin:0;font-size:1.0em;font-weight:700;color:{c['primary']};">{proj.name}</h3>
                <div>{links}</div>
              </div>
              <p style="margin:6px 0;color:#475569;font-size:0.88em;line-height:1.5;">{proj.description}</p>
              <div style="margin-top:6px;">{techs}</div>
            </div>"""

        education_html = ""
        for edu in s.education:
            gpa_text = f" · GPA: {edu.gpa}" if edu.gpa else ""
            edu_period = f"{edu.start_year} – {edu.end_year}" if edu.start_year else ""
            education_html += f"""
            <div style="margin-bottom:14px;">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:4px;">
                <div>
                  <h3 style="margin:0;font-size:1.0em;font-weight:700;color:{c['primary']};">{edu.degree}{' in ' + edu.field if edu.field else ''}</h3>
                  <p style="margin:2px 0;color:#64748b;font-size:0.9em;">{edu.institution}{gpa_text}</p>
                </div>
                <span style="background:{c['light']};color:{c['primary']};padding:3px 10px;border-radius:12px;font-size:0.8em;font-weight:600;">{edu_period}</span>
              </div>
            </div>"""

        certifications_html = ""
        if s.certifications:
            certs = "".join(
                f'<div style="display:flex;align-items:center;gap:8px;margin-bottom:8px;">'
                f'<span style="color:{c["accent"]};font-size:1.1em;">◆</span>'
                f'<div><p style="margin:0;font-size:0.9em;font-weight:600;color:{c["primary"]};">{cert.name}</p>'
                f'<p style="margin:0;font-size:0.8em;color:#64748b;">{cert.issuer} · {cert.date}</p></div></div>'
                for cert in s.certifications
            )
            certifications_html = f"""
            <div style="margin-bottom:28px;">
              <h2 style="font-size:1.1em;font-weight:700;color:{c['primary']};text-transform:uppercase;letter-spacing:1px;
                         border-bottom:2px solid {c['accent']};padding-bottom:6px;margin-bottom:16px;">Certifications</h2>
              {certs}
            </div>"""

        social_html = ""
        if s.social:
            links = []
            if s.social.linkedin:
                links.append(f'<a href="{s.social.linkedin}" style="color:{c["accent"]};text-decoration:none;font-size:0.85em;">LinkedIn</a>')
            if s.social.github:
                links.append(f'<a href="{s.social.github}" style="color:{c["accent"]};text-decoration:none;font-size:0.85em;">GitHub</a>')
            if s.social.portfolio:
                links.append(f'<a href="{s.social.portfolio}" style="color:{c["accent"]};text-decoration:none;font-size:0.85em;">Portfolio</a>')
            social_html = " · ".join(links)

        contact_items = []
        if s.email: contact_items.append(f'<span>✉ {s.email}</span>')
        if s.phone: contact_items.append(f'<span>📱 {s.phone}</span>')
        if s.location: contact_items.append(f'<span>📍 {s.location}</span>')
        contact_line = " &nbsp;·&nbsp; ".join(contact_items)

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{s.name} — Resume</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{ font-family: -apple-system, 'Segoe UI', system-ui, sans-serif; background: #f8fafc; color: #1e293b; }}
    @media print {{
      body {{ background: white; }}
      .resume-wrapper {{ box-shadow: none !important; margin: 0 !important; }}
    }}
  </style>
</head>
<body>
<div class="resume-wrapper" style="max-width:820px;margin:0 auto;background:white;box-shadow:0 4px 24px rgba(0,0,0,0.08);
     border-radius:12px;overflow:hidden;">

  <!-- Header -->
  <div style="background:linear-gradient(135deg,{c['primary']} 0%,{c['accent']} 100%);padding:36px 40px;color:white;">
    <h1 style="font-size:2.2em;font-weight:800;margin-bottom:4px;letter-spacing:-0.5px;">{s.name}</h1>
    <p style="font-size:1.1em;opacity:0.9;margin-bottom:12px;font-weight:500;">{s.target_role or s.degree}</p>
    <div style="font-size:0.88em;opacity:0.85;display:flex;flex-wrap:wrap;gap:8px;">{contact_line}</div>
    {'<div style="margin-top:10px;">' + social_html + '</div>' if social_html else ''}
  </div>

  <!-- Body -->
  <div style="display:flex;gap:0;">

    <!-- Left Column -->
    <div style="width:35%;background:{c['light']};padding:28px 24px;min-height:600px;">

      <!-- Skills -->
      <div style="margin-bottom:28px;">
        <h2 style="font-size:0.95em;font-weight:700;color:{c['primary']};text-transform:uppercase;letter-spacing:1.5px;
                   margin-bottom:14px;padding-bottom:6px;border-bottom:2px solid {c['accent']};">Skills</h2>
        <div style="line-height:2.2;">{skills_html}</div>
      </div>

      <!-- Education -->
      {'<div style="margin-bottom:28px;"><h2 style="font-size:0.95em;font-weight:700;color:' + c["primary"] + ';text-transform:uppercase;letter-spacing:1.5px;margin-bottom:14px;padding-bottom:6px;border-bottom:2px solid ' + c["accent"] + ';">Education</h2>' + education_html + '</div>' if education_html else ''}

      <!-- Languages -->
      {('<div style="margin-bottom:28px;"><h2 style="font-size:0.95em;font-weight:700;color:' + c["primary"] + ';text-transform:uppercase;letter-spacing:1.5px;margin-bottom:14px;padding-bottom:6px;border-bottom:2px solid ' + c["accent"] + ';">Languages</h2>' + "".join(f'<p style="color:#475569;font-size:0.9em;margin-bottom:6px;">◉ {lang}</p>' for lang in s.languages) + '</div>') if s.languages else ''}

      <!-- Certifications (sidebar) -->
      {certifications_html}

    </div>

    <!-- Right Column -->
    <div style="flex:1;padding:28px 32px;">

      <!-- Summary -->
      {('<div style="margin-bottom:28px;"><h2 style="font-size:1.1em;font-weight:700;color:' + c["primary"] + ';text-transform:uppercase;letter-spacing:1px;border-bottom:2px solid ' + c["accent"] + ';padding-bottom:6px;margin-bottom:14px;">Professional Summary</h2><p style="color:#475569;line-height:1.7;font-size:0.92em;">' + s.summary + '</p></div>') if s.summary else ''}

      <!-- Experience -->
      {('<div style="margin-bottom:28px;"><h2 style="font-size:1.1em;font-weight:700;color:' + c["primary"] + ';text-transform:uppercase;letter-spacing:1px;border-bottom:2px solid ' + c["accent"] + ';padding-bottom:6px;margin-bottom:16px;">Experience</h2>' + experience_html + '</div>') if experience_html else ''}

      <!-- Projects -->
      {('<div style="margin-bottom:28px;"><h2 style="font-size:1.1em;font-weight:700;color:' + c["primary"] + ';text-transform:uppercase;letter-spacing:1px;border-bottom:2px solid ' + c["accent"] + ';padding-bottom:6px;margin-bottom:16px;">Projects</h2>' + projects_html + '</div>') if projects_html else ''}

    </div>
  </div>

  <!-- Footer -->
  <div style="background:{c['light']};padding:12px 40px;text-align:center;border-top:1px solid {c['accent']}20;">
    <p style="font-size:0.78em;color:#94a3b8;">Generated by AI Resume & Portfolio Builder · {s.name}</p>
  </div>
</div>
</body>
</html>"""

    # ─── Classic Template ──────────────────────────────────────────────────────
    def _classic_template(self, s: StudentProfile, c: dict) -> str:
        skills_line = " · ".join(s.skills)

        experience_html = ""
        for exp in s.experience:
            bullets = "".join(f'<li style="margin-bottom:3px;">{b}</li>' for b in (exp.description or []))
            date_range = f"{exp.start_date} – {'Present' if exp.current else exp.end_date}"
            experience_html += f"""
            <div style="margin-bottom:16px;">
              <div style="display:flex;justify-content:space-between;">
                <strong style="color:{c['primary']};">{exp.title}, {exp.company}</strong>
                <span style="color:#666;font-size:0.88em;">{date_range}</span>
              </div>
              <p style="color:#555;font-size:0.85em;margin:2px 0;">{exp.location}</p>
              {'<ul style="margin-top:6px;padding-left:18px;font-size:0.9em;color:#444;">' + bullets + '</ul>' if bullets else ''}
            </div>"""

        projects_html = ""
        for proj in s.projects:
            tech = ", ".join(proj.technologies)
            projects_html += f"""
            <div style="margin-bottom:14px;">
              <strong style="color:{c['primary']};">{proj.name}</strong>
              <span style="color:#666;font-size:0.85em;"> — {tech}</span>
              <p style="margin:4px 0;font-size:0.88em;color:#444;">{proj.description}</p>
            </div>"""

        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{s.name} Resume</title></head>
<body style="font-family:Georgia,serif;max-width:750px;margin:30px auto;padding:30px;color:#222;line-height:1.6;">
  <div style="text-align:center;border-bottom:3px double {c['primary']};padding-bottom:20px;margin-bottom:20px;">
    <h1 style="font-size:2em;color:{c['primary']};margin-bottom:4px;">{s.name}</h1>
    <p style="color:#555;">{s.email} · {s.phone} · {s.location}</p>
    <p style="color:{c['accent']};font-weight:bold;">{s.target_role}</p>
  </div>
  {('<p style="font-size:0.95em;color:#333;margin-bottom:20px;line-height:1.7;">' + s.summary + '</p>') if s.summary else ''}
  <h2 style="color:{c['primary']};border-bottom:1px solid {c['accent']};font-size:1.1em;text-transform:uppercase;letter-spacing:2px;">Skills</h2>
  <p style="color:#444;margin:8px 0 18px;">{skills_line}</p>
  {'<h2 style="color:' + c["primary"] + ';border-bottom:1px solid ' + c["accent"] + ';font-size:1.1em;text-transform:uppercase;letter-spacing:2px;">Experience</h2><div style="margin-top:12px;">' + experience_html + '</div>' if experience_html else ''}
  {'<h2 style="color:' + c["primary"] + ';border-bottom:1px solid ' + c["accent"] + ';font-size:1.1em;text-transform:uppercase;letter-spacing:2px;margin-top:20px;">Projects</h2><div style="margin-top:12px;">' + projects_html + '</div>' if projects_html else ''}
  {'<h2 style="color:' + c["primary"] + ';border-bottom:1px solid ' + c["accent"] + ';font-size:1.1em;text-transform:uppercase;letter-spacing:2px;margin-top:20px;">Education</h2>' + "".join(f'<p style="margin:8px 0;"><strong>{e.degree}</strong> — {e.institution} ({e.end_year})</p>' for e in s.education) if s.education else ''}
</body></html>"""

    # ─── Creative Template ─────────────────────────────────────────────────────
    def _creative_template(self, s: StudentProfile, c: dict) -> str:
        skills_html = "".join(
            f'<span style="background:{c["accent"]};color:white;padding:4px 12px;border-radius:4px;font-size:0.82em;font-weight:600;margin:3px 2px;display:inline-block;">{sk}</span>'
            for sk in s.skills
        )
        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{s.name} Resume</title></head>
<body style="font-family:'Segoe UI',sans-serif;margin:0;padding:0;background:#0f172a;color:white;">
<div style="max-width:800px;margin:0 auto;background:#1e293b;">
  <div style="background:linear-gradient(135deg,{c['accent']},{c['primary']});padding:40px;text-align:center;">
    <div style="width:80px;height:80px;background:rgba(255,255,255,0.2);border-radius:50%;margin:0 auto 16px;
                display:flex;align-items:center;justify-content:center;font-size:2em;font-weight:800;">
      {s.name[0]}</div>
    <h1 style="font-size:2em;font-weight:800;margin-bottom:6px;">{s.name}</h1>
    <p style="opacity:0.9;font-size:1.1em;">{s.target_role}</p>
    <p style="opacity:0.75;font-size:0.88em;margin-top:8px;">{s.email} · {s.phone} · {s.location}</p>
  </div>
  <div style="padding:32px 40px;">
    {('<div style="background:#334155;padding:20px;border-radius:8px;margin-bottom:24px;border-left:4px solid ' + c["accent"] + ';"><p style="line-height:1.7;color:#cbd5e1;">' + s.summary + '</p></div>') if s.summary else ''}
    <h2 style="color:{c['accent']};font-size:0.9em;text-transform:uppercase;letter-spacing:3px;margin-bottom:14px;">⚡ Skills</h2>
    <div style="margin-bottom:28px;line-height:2.4;">{skills_html}</div>
    {'<h2 style="color:' + c["accent"] + ';font-size:0.9em;text-transform:uppercase;letter-spacing:3px;margin-bottom:14px;">🎓 Education</h2>' + "".join(f'<div style="margin-bottom:12px;"><p style="font-weight:700;color:white;">{e.degree}</p><p style="color:#94a3b8;font-size:0.88em;">{e.institution} · {e.end_year}</p></div>' for e in s.education) if s.education else ''}
  </div>
</div></body></html>"""

    # ─── Minimal Template ──────────────────────────────────────────────────────
    def _minimal_template(self, s: StudentProfile, c: dict) -> str:
        return f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{s.name}</title></head>
<body style="font-family:-apple-system,sans-serif;max-width:680px;margin:40px auto;padding:20px;color:#1a1a1a;line-height:1.8;">
  <h1 style="font-size:2.4em;font-weight:900;color:{c['primary']};letter-spacing:-1px;margin-bottom:4px;">{s.name}</h1>
  <p style="color:#666;margin-bottom:4px;">{s.target_role}</p>
  <p style="color:#888;font-size:0.88em;margin-bottom:24px;">{s.email} · {s.phone} · {s.location}</p>
  <hr style="border:none;border-top:2px solid {c['accent']};margin-bottom:24px;">
  {('<p style="color:#333;margin-bottom:24px;">' + s.summary + '</p>') if s.summary else ''}
  <h2 style="font-size:0.8em;text-transform:uppercase;letter-spacing:3px;color:{c['accent']};margin-bottom:10px;">Skills</h2>
  <p style="color:#444;margin-bottom:24px;">{' · '.join(s.skills)}</p>
  {'<h2 style="font-size:0.8em;text-transform:uppercase;letter-spacing:3px;color:' + c["accent"] + ';margin-bottom:10px;">Education</h2>' + "".join(f'<div style="margin-bottom:12px;"><strong>{e.degree}</strong><br><span style="color:#666;font-size:0.9em;">{e.institution} · {e.end_year}</span></div>' for e in s.education) if s.education else ''}
</body></html>"""
