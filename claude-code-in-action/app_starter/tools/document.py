from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pydantic import Field
import os


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(description="Path to the PDF or DOCX file to convert")
) -> str:
    """Converts a PDF or DOCX file to markdown-formatted text.

    Takes the path to a document file, reads it, and converts its contents
    to markdown format using the MarkItDown library.

    When to use:
    - When you need to convert PDF or DOCX documents to markdown
    - When you have a file path rather than binary data
    - When you need to process document files for text analysis

    Examples:
    >>> document_path_to_markdown("/path/to/document.pdf")
    '# Document Title\\n\\nDocument content...'
    >>> document_path_to_markdown("/path/to/report.docx")  
    '## Report\\n\\n- Item 1\\n- Item 2'
    """
    # Validate file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Validate file is not a directory
    if os.path.isdir(file_path):
        raise ValueError(f"Path is a directory, not a file: {file_path}")
    
    # Determine file type from extension
    _, ext = os.path.splitext(file_path.lower())
    if ext == '.pdf':
        file_type = 'pdf'
    elif ext in ['.docx', '.doc']:
        file_type = 'docx'
    else:
        raise ValueError(f"Unsupported file type: {ext}. Only PDF and DOCX files are supported.")
    
    # Read file as binary data
    with open(file_path, 'rb') as f:
        binary_data = f.read()
    
    # Use existing binary conversion function
    return binary_document_to_markdown(binary_data, file_type)
