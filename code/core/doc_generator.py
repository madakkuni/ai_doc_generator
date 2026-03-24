def create_doc(content, project_name):
    """
    Generate Markdown README file
    """

    # Clean project name (avoid spaces / special chars)
    safe_name = project_name.replace(" ", "_").lower()

    file_name = f"{safe_name}_readme.md"

    # Add standard header
    final_content = f"# {project_name}\n\n" + content

    with open(file_name, "w", encoding="utf-8") as f:
        f.write(final_content)

    return file_name