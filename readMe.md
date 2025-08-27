# Resume Builder with Streamlit

This project allows users to generate customized resumes based on a JSON input. Users can input a job description, paste JSON data for the resume, preview it in HTML format, and download the final formatted resume as a DOCX file. It leverages the Streamlit framework for the front-end interface and various libraries for generating the document and HTML previews.

## Project Structure

* `app.py`: The main application file that powers the Streamlit app. It allows users to input resume data, displays a preview, and generates the final DOCX file for download.
* `html_preview.py`: Contains the logic for generating an HTML preview of the resume.
* `resume_generator.py`: Contains functions for generating and formatting the resume as a DOCX file.

## Requirements

To run this project, you need Python 3.7+ and the following libraries:

* streamlit
* python-docx
* json
* os
* base64

Install the required packages using pip:

```bash
pip install streamlit python-docx
```

## Setup and Usage

### 1. Clone the repository

```bash
git clone https://github.com/your-username/resume-builder.git
cd resume-builder
```

### 2. Run the Streamlit App

You can run the app using the following command:

```bash
streamlit run app.py
```

This will open the app in your default web browser. You will be able to enter a job description and paste your resume data in JSON format. The app will show a live preview of your resume, which you can download as a DOCX file by clicking the "Download Resume" button.

### 3. Sample Resume JSON

The `app.py` file loads a default sample resume JSON (`sample_resume.json`) to help you get started. You can modify this sample JSON or create your own JSON file by following the structure below:

```json
{
    "name": "John Doe",
    "contact": {
        "location": "New York, USA",
        "phone": "(123) 456-7890",
        "email": "john.doe@example.com",
        "linkedin": "linkedin.com/in/johndoe",
        "github": "github.com/johndoe"
    },
    "summary": "Experienced software engineer with a passion for developing scalable and efficient applications.",
    "experience": [
        {
            "company": "TechCorp",
            "location": "San Francisco, CA",
            "position": "Software Engineer",
            "duration": "2019 - Present",
            "description": [
                "Developed full-stack web applications using React, Node.js, and MongoDB.",
                "Collaborated with cross-functional teams to design and implement new features."
            ]
        }
    ],
    "education": [
        {
            "institution": "University of Tech",
            "location": "San Francisco, CA",
            "degree": "Bachelor of Science in Computer Science",
            "year": "2018",
            "extras": ["Dean's List", "Hackathon Winner"]
        }
    ],
    "skills": ["Python", "JavaScript", "React", "SQL", "Docker"],
    "activities": ["Open Source Contributor", "Mentor at Tech Meetups"],
    "publications": {
        "journal": [
            {
                "authors": "John Doe, Jane Smith",
                "year": "2020",
                "title": "Scaling Web Applications",
                "journal": "Tech Journal",
                "doi": "https://doi.org/123456789"
            }
        ]
    }
}
```

### 4. Resume Generation Process

1. **Enter Job Description (optional):** Provide a brief description of the job you're applying to. This field is optional, but it can help tailor the resume.
2. **Paste Resume JSON:** Paste your resume data in JSON format into the provided text area.
3. **Generate Resume:** Once you've input the necessary information, click the "Generate Resume" button to generate the resume in two formats:

   * **HTML Preview:** See a live preview of your resume.
   * **Download DOCX:** Download the formatted resume as a `.docx` file.

## Code Explanation

### `app.py`

This is the main file that runs the Streamlit app. It includes:

* **Input Sections:** Users input their resume data via a text area, either by pasting the JSON data or entering a job description.
* **HTML Preview:** The `generate_html_preview` function is called to display an HTML preview of the resume.
* **DOCX Generation:** The `create_docx_resume` function generates the final resume as a DOCX file that can be downloaded.

### `html_preview.py`

This file contains functions for generating an HTML preview of the resume. The `generate_html_preview` function takes the resume data and formats it into an HTML layout that can be rendered directly in the browser.

### `resume_generator.py`

This file contains functions to generate the resume as a DOCX file. It uses the `python-docx` library to format the resume in a structured way, applying appropriate fonts, styles, and alignment.

Key functions in `resume_generator.py` include:

* **`create_docx_resume`:** The main function to create and return a DOCX file based on the provided resume JSON.
* **`add_header`:** Adds the resume header with name and contact details.
* **`add_section_title`, `add_two_column_line`, `add_bullets`:** Helper functions for adding various sections to the resume, such as professional experience, education, and skills.

## Contributing

If you'd like to contribute to this project, feel free to fork the repository and submit a pull request with your changes.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
