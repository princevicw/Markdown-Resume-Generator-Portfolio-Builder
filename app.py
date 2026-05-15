import streamlit as st
import json
import yaml
from jinja2 import Environment, FileSystemLoader
from pathlib import Path

# Set up Jinja2 environment
TEMPLATES_DIR = Path(__file__).parent / "templates"
env = Environment(loader=FileSystemLoader(TEMPLATES_DIR))

# Streamlit UI
st.title("Markdown Resume Generator & Portfolio Builder")

# File upload or form input
uploaded_file = st.file_uploader("Upload JSON/YAML file", type=["json", "yaml"])
if uploaded_file:
    try:
        if uploaded_file.name.endswith(".json"):
            data = json.load(uploaded_file)
        elif uploaded_file.name.endswith(".yaml"):
            data = yaml.safe_load(uploaded_file)
        else:
            st.error("Unsupported file format.")
            st.stop()
    except Exception as e:
        st.error(f"Error reading file: {e}")
        st.stop()
else:
    st.subheader("Or fill out the form below:")
    data = {
        "name": st.text_input("Name"),
        "title": st.text_input("Title"),
        "summary": st.text_area("Summary"),
        "skills": st.text_area("Skills (comma-separated)"),
        "projects": st.text_area("Projects (one per line)"),
    }

# Generate files
if st.button("Generate Resume"):
    template = env.get_template("resume_template.md")
    markdown_output = template.render(data=data)
    html_template = env.get_template("resume_template.html")
    html_output = html_template.render(data=data)

    # Save files
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    markdown_path = output_dir / "README.md"
    html_path = output_dir / "resume.html"
    markdown_path.write_text(markdown_output)
    html_path.write_text(html_output)

    # Provide download links
    st.success("Resume generated successfully!")
    st.download_button("Download Markdown", markdown_output, file_name="README.md")
    st.download_button("Download HTML", html_output, file_name="resume.html")
