from io import BytesIO
from pathlib import Path

from markitdown import MarkItDown, StreamInfo
from pydantic import Field

SUPPORTED_EXTENSIONS = (".pdf", ".docx")


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(
        description="Path to a PDF or DOCX file on the server's filesystem. "
        "Relative paths resolve against the server's working directory."
    ),
) -> str:
    """Convert a PDF or DOCX file to markdown.

    Reads the file at the given path and returns its content as
    markdown-formatted text. The document type is determined by the file
    extension, which is case-insensitive. Raises an error if the file does not
    exist or is not a PDF or DOCX file.

    When to use:
    - When you need to read the content of a local PDF or DOCX document

    When not to use:
    - When the file is already plain text or markdown
    - When the document is a URL rather than a local file

    Examples:
    >>> document_path_to_markdown("docs/overview.docx")
    '# Overview\\n\\nThe Model Context Protocol allows...'
    """
    file_path = Path(path)
    extension = file_path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{extension}' for '{path}'. "
            f"Supported types: {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    return binary_document_to_markdown(file_path.read_bytes(), extension)
