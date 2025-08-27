from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from io import BytesIO
import os

FONT_NAME = 'Times New Roman'
# Arial, Calibri, or Times New Roman
# ----------------- DOCX GENERATION CODE ----------------- #
def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('r:id'), r_id)

    new_run = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    
    # Style
    rStyle = OxmlElement('w:rStyle')
    rStyle.set(qn('w:val'), 'Hyperlink')
    rPr.append(rStyle)
    new_run.append(rPr)
    
    text_elem = OxmlElement('w:t')
    text_elem.text = text
    new_run.append(text_elem)

    hyperlink.append(new_run)
    
    paragraph._element.append(hyperlink)

def add_header(doc, name, contact_dict, symbol_dir="symbols"):
    # Add name
    p = doc.add_paragraph()
    run = p.add_run(name.upper())
    run.font.name = FONT_NAME
    run.font.size = Pt(14)
    run.bold = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Contact info with icons and pipe separators
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    contact_order = ["location", "phone", "email", "linkedin", "orcid", "gscholar", "github"]
    first_item = True

    for key in contact_order:
        value = contact_dict.get(key, "")
        if not value:
            continue

        if not first_item:
            # Add pipe separator
            pipe = p.add_run(" | ")
            pipe.font.name = FONT_NAME
            pipe.font.size = Pt(9)
        else:
            first_item = False

        # Add icon if available
        icon_path = os.path.join(os.getcwd(), symbol_dir, f"{key}.png")
        try:
            run_icon = p.add_run()
            run_icon.add_picture(icon_path, width=Inches(0.12))
        except Exception as e:
            print(f"Exception loading icon for {key}: {e}")
            run_icon = p.add_run(f"[{key}] ")

        # Add the text value
        run_text = p.add_run(f" {value} ")
        run_text.font.name = FONT_NAME
        run_text.font.size = Pt(9)

    return doc

def add_section_title(doc, title):
    p = doc.add_paragraph()
    run = p.add_run(title.upper())
    run.font.name = FONT_NAME
    run.font.size = Pt(11)
    run.bold = True

    # Add bottom border
    p_format = p.paragraph_format
    p_format.space_after = Pt(3)
    p_format.space_before = Pt(12)

    p_border = p._element.get_or_add_pPr()
    border = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '000000')
    border.append(bottom)
    p_border.append(border)

def add_two_column_line(doc, left_text, right_text, bold=False):
    p = doc.add_paragraph()
    tab_stop_pos = Inches(6.5)
    p.paragraph_format.tab_stops.clear_all()
    p.paragraph_format.tab_stops.add_tab_stop(tab_stop_pos, WD_ALIGN_PARAGRAPH.RIGHT)
    run = p.add_run(f"{left_text}\t{right_text}")
    run.font.name = FONT_NAME
    run.font.size = Pt(10.5)
    run.bold = bold

def add_bullets(doc, bullet_list):
    for bullet in bullet_list:
        p = doc.add_paragraph(style='List Bullet')
        run = p.add_run(bullet)
        run.font.name = FONT_NAME
        run.font.size = Pt(10.5)

def add_labeled_section(doc, label, content):
    p = doc.add_paragraph()
    run = p.add_run(label)
    run.bold = True
    run.font.name = FONT_NAME
    run.font.size = Pt(10.5)
    
    p.add_run(" " + content).font.size = Pt(10.5)
    p.runs[-1].font.name = FONT_NAME


def add_publications_section(doc, publications):
    add_section_title(doc, "Publications")
    
    for section, items in publications.items():
        if not items:
            continue

        subsection_name = section.replace("_", " ").title()
        p = doc.add_paragraph()
        run = p.add_run(subsection_name + ":")
        run.font.name = FONT_NAME
        run.font.size = Pt(10.5)
        run.bold = True

        for pub in items:
            p = doc.add_paragraph(style='List Bullet')
            p.paragraph_format.left_indent = Inches(0.25)

            authors = pub.get('authors', '')
            year = pub.get('year', '')
            title = pub.get('title', '')

            # Add author and year

            run = p.add_run(f"{authors} ({year}). ")
            run.font.name = FONT_NAME
            run.font.size = Pt(10.5)

            # Add hyperlink title or plain title
            link = pub.get('doi') or pub.get('url')
            if link:
                add_hyperlink(p, title, link)
            else:
                run = p.add_run(title)
                run.font.name = FONT_NAME
                run.font.size = Pt(10.5)
                
            # Add period after title
            run = p.add_run(". ")
            run.font.name = FONT_NAME
            run.font.size = Pt(10.5)

            # Reference formatting
            if section == 'journal':
                ref = pub.get('journal', '')
            elif section == 'conference':
                ref = f"In {pub.get('conference', '')}"
            elif section == 'book_chapter':
                ref = f"In {pub.get('book', '')}, {pub.get('publisher', '')}"
            else:
                ref = ""

            if ref:
                run = p.add_run(ref + ".")
                run.font.name = FONT_NAME
                run.font.size = Pt(10.5)
                run.italic = True

    return doc
  
def create_docx_resume(resume_json):
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)


    # Start building
    name = resume_json.get("name", "Your Name")
    contact_info = resume_json.get("contact", "")
    title = resume_json.get("title", "")
    add_header(doc, name, contact_info)

    # Summary
    if "summary" in resume_json:
        add_section_title(doc, "Summary")
        p = doc.add_paragraph()

        run = p.add_run(resume_json["summary"])
        run.font.name = FONT_NAME
        run.font.size = Pt(10.5)


    # Experience
    if "experience" in resume_json:
        add_section_title(doc, "Professional Experience")
        for exp in resume_json["experience"]:

            company = exp.get("company", "")
            location = exp.get("location", "")
            position = exp.get("position", "")
            duration = exp.get("duration", "")
            responsibilities = exp.get("description", [])
            add_two_column_line(doc, f"{company}, {location}", duration, bold=True)
            doc.add_paragraph(position).runs[0].font.size = Pt(10.5)
            doc.paragraphs[-1].runs[0].font.name = FONT_NAME

            if isinstance(responsibilities, str):
                responsibilities = [responsibilities]
            add_bullets(doc, responsibilities)

    # Projects
    if "projects" in resume_json and resume_json["projects"]:
        add_section_title(doc, "Projects")
        for proj in resume_json["projects"]:
            doc.add_paragraph(proj["name"], style='Heading 3')
            doc.paragraphs[-1].runs[0].font.size = Pt(10.5)
            doc.add_paragraph(proj["description"]).runs[0].font.size = Pt(10.5)

    

    # Education
    if "education" in resume_json and resume_json["education"]:
        add_section_title(doc, "Education")
        for edu in resume_json["education"]:
            institution = edu.get("institution", "")
            location = edu.get("location", "")
            degree = edu.get("degree", "")
            year = edu.get("year", "")
            extras = edu.get("extras", [])
            add_two_column_line(doc, f"{institution}, {location}", year, bold=True)
            doc.add_paragraph(degree).runs[0].font.size = Pt(10.5)
            doc.paragraphs[-1].runs[0].font.name = FONT_NAME

            for line in extras:
                doc.add_paragraph(line).runs[0].font.size = Pt(10.5)
                doc.paragraphs[-1].runs[0].font.name = FONT_NAME

    # Certifications
    if "certifications" in resume_json and resume_json["certifications"]:
        add_section_title(doc, "Certifications")
        for cert in resume_json["certifications"]:
            p = doc.add_paragraph(style='List Bullet')
            run = p.add_run(cert)
            run.font.name = FONT_NAME
            run.font.size = Pt(10.5)

    # Skills & Other
    if "skills" in resume_json or "activities" in resume_json:
        add_section_title(doc, "Skills & Other")
        if "skills" in resume_json:
            add_labeled_section(doc, "Skills:", ", ".join(resume_json["skills"]))
        if "activities" in resume_json:
            add_labeled_section(doc, "Activities:", ", ".join(resume_json["activities"]))
    
    # Publications
    if "publications" in resume_json:
        add_publications_section(doc, resume_json["publications"])

    #  # Save to file
    # DIR = os.path.join("GeneratedResumes")
    # os.makedirs(DIR, exist_ok=True)

    # doc.save(output_path)
    # print(f"Resume saved to {output_path}")

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer
