import os
import base64
from pathlib import Path

def image_to_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")

def generate_html_preview(resume_json, symbol_dir="symbols"):
    html = "<div style='font-family: Times New Roman; font-size:12pt;'>"

    def section_title(title):
        return f"<h4 style='border-bottom: 1px solid black; margin-top: 1.5em;'>{title.upper()}</h4>"

    # Header: Name
    html += f"<h2 style='text-align:center; margin-bottom: 0;'>{resume_json['name'].upper()}</h2>"

    # Header: Contact info with inline base64 icons
    html += "<p style='text-align:center; font-size:10pt;'>"
    contact_order = ["location", "phone", "email", "linkedin", "orcid", "gscholar", "github"]
    contact_items = []
    for key in contact_order:
        value = resume_json["contact"].get(key, "")
        if not value:
            continue
        icon_path = Path(symbol_dir) / f"{key}.png"
        if icon_path.exists():
            base64_icon = image_to_base64(icon_path)
            icon_html = f"<img src='data:image/png;base64,{base64_icon}' width='12' style='vertical-align: middle; margin-right: 4px;'/>"
        else:
            icon_html = ""
        contact_items.append(f"{icon_html}{value}")
    html += " | ".join(contact_items)
    html += "</p>"

    # Summary
    html += section_title("Summary")
    html += f"<p>{resume_json['summary']}</p>"

    # Experience
    html += section_title("Professional Experience")
    for exp in resume_json["experience"]:
        html += f"<p><b>{exp['company']}, {exp['location']}</b><span style='float:right;'>{exp['duration']}</span></p>"
        html += f"<p><i>{exp['position']}</i></p>"
        html += "<ul>" + "".join(f"<li>{line}</li>" for line in exp["description"]) + "</ul>"

    # Projects
    if resume_json.get("projects"):
        html += section_title("Projects")
        for proj in resume_json["projects"]:
            html += f"<p><b>{proj['name']}</b></p>"
            html += f"<p>{proj['description']}</p>"

    # Education
    if resume_json.get("education"):
        html += section_title("Education")
        for edu in resume_json["education"]:
            html += f"<p><b>{edu['institution']}, {edu['location']}</b><span style='float:right;'>{edu['year']}</span></p>"
            html += f"<p><i>{edu['degree']}</i></p>"
            for line in edu["extras"]:
                html += f"<p>{line}</p>"

    # Certifications
    if resume_json.get("certifications"):
        html += section_title("Certifications")
        html += "<ul>" + "".join(f"<li>{cert}</li>" for cert in resume_json["certifications"]) + "</ul>"

    # Skills & Activities
    html += section_title("Skills & Other")
    html += f"<p><b>Skills:</b> {', '.join(resume_json['skills'])}</p>"
    html += f"<p><b>Activities:</b> {', '.join(resume_json['activities'])}</p>"

    # Publications
    if "publications" in resume_json:
        html += section_title("Publications")
        for section, pubs in resume_json["publications"].items():
            html += f"<p><b>{section.replace('_', ' ').title()}:</b></p><ul>"
            for pub in pubs:
                title = pub.get("title", "")
                author = pub.get("authors", "")
                year = pub.get("year", "")
                if section == "journal":
                    ref = pub.get("journal", "")
                elif section == "conference":
                    ref = pub.get("conference", "")
                elif section == "book_chapter":
                    ref = f"{pub.get('book', '')}, {pub.get('publisher', '')}"
                else:
                    ref = ""
                link = pub.get("doi") or pub.get("url", "")
                if link:
                    html += f"<li>{author} ({year}). <a href='{link}' target='_blank'>{title}</a>. <i>{ref}</i></li>"
                else:
                    html += f"<li>{author} ({year}). {title}. <i>{ref}</i></li>"
            html += "</ul>"

    html += "</div>"
    return html
# ----------------- HTML PREVIEW FUNCTION ----------------- #
def generate_html_preview2(resume_json):
    name = f"<h1 style='text-align:center;'>{resume_json.get('name', '').upper()}</h1>"
    contact = f"<p style='text-align:center; font-size:10pt'>{resume_json.get('contact', '')}</p>"

    html = name + contact

    def section(title): return f"<h3 style='border-bottom:1px solid #000;'>{title.upper()}</h3>"

    html += section("Summary")
    html += f"<p>{resume_json.get('summary', '')}</p>"

    html += section("Professional Experience")
    for exp in resume_json.get("experience", []):
        html += f"<p><b>{exp['company']}, {exp['location']}</b><span style='float:right'>{exp['duration']}</span></p>"
        html += f"<p style='margin-top:-10px;'>{exp['position']}</p>"
        html += "<ul>" + "".join([f"<li>{line}</li>" for line in exp["description"]]) + "</ul>"

    html += section("Projects")
    for proj in resume_json.get("projects", []):
        html += f"<p><b>{proj['name']}</b></p><p>{proj['description']}</p>"

    html += section("Certifications")
    html += "<ul>" + "".join([f"<li>{c}</li>" for c in resume_json.get("certifications", [])]) + "</ul>"

    html += section("Education")
    for edu in resume_json.get("education", []):
        html += f"<p><b>{edu['institution']}, {edu['location']}</b><span style='float:right'>{edu['year']}</span></p>"
        html += f"<p style='margin-top:-10px;'>{edu['degree']}</p>"
        for line in edu["extras"]:
            html += f"<p>{line}</p>"

    html += section("Skills & Other")
    html += f"<p><b>Skills:</b> {', '.join(resume_json.get('skills', []))}</p>"
    if resume_json.get("activities"):
        html += f"<p><b>Activities:</b> {resume_json['activities']}</p>"

    html += section("Publications")
    for sec, pubs in resume_json.get("publications", {}).items():
        html += f"<p><b>{sec.title().replace('_', ' ')}:</b></p><ul>"
        for p in pubs:
            authors = p.get('authors', '')
            year = p.get('year', '')
            title = p.get('title', '')
            if p.get("doi") or p.get("url"):
                html += f"<li>{authors} ({year}). <a href='{p.get('doi') or p.get('url')}'>{title}</a></li>"
            else:
                html += f"<li>{authors} ({year}). {title}.</li>"
        html += "</ul>"

    return html