import os
import shutil
from pathlib import Path

import pytest
from tools.document import binary_document_to_markdown, document_path_to_markdown


class TestBinaryDocumentToMarkdown:
    # Define fixture paths
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_fixture_files_exist(self):
        """Verify test fixtures exist."""
        assert os.path.exists(self.DOCX_FIXTURE), (
            f"DOCX fixture not found at {self.DOCX_FIXTURE}"
        )
        assert os.path.exists(self.PDF_FIXTURE), (
            f"PDF fixture not found at {self.PDF_FIXTURE}"
        )

    def test_binary_document_to_markdown_with_docx(self):
        """Test converting a DOCX document to markdown."""
        # Read binary content from the fixture
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()

        # Call function
        result = binary_document_to_markdown(docx_data, "docx")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result

    def test_binary_document_to_markdown_with_pdf(self):
        """Test converting a PDF document to markdown."""
        # Read binary content from the fixture
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()

        # Call function
        result = binary_document_to_markdown(pdf_data, "pdf")

        # Basic assertions to check the conversion was successful
        assert isinstance(result, str)
        assert len(result) > 0
        # Check for typical markdown formatting - this will depend on your actual test file
        assert "#" in result or "-" in result or "*" in result


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = Path(__file__).parent / "fixtures"
    DOCX_FIXTURE = FIXTURES_DIR / "mcp_docs.docx"
    PDF_FIXTURE = FIXTURES_DIR / "mcp_docs.pdf"

    def test_converts_docx(self):
        """A DOCX path returns the document's content as markdown."""
        result = document_path_to_markdown(str(self.DOCX_FIXTURE))

        assert "# Overview" in result
        assert "Build MCP clients that can connect to any MCP server" in result

    def test_converts_pdf(self):
        """A PDF path returns the document's content."""
        result = document_path_to_markdown(str(self.PDF_FIXTURE))

        # PDF conversion extracts text only, so there is no heading syntax
        assert "Overview" in result
        assert "Build MCP clients that can connect to any MCP server" in result

    @pytest.mark.parametrize("fixture", [DOCX_FIXTURE, PDF_FIXTURE], ids=["docx", "pdf"])
    def test_matches_binary_conversion(self, fixture: Path):
        """The result equals converting the file's bytes directly."""
        expected = binary_document_to_markdown(
            fixture.read_bytes(), fixture.suffix.lstrip(".")
        )

        assert document_path_to_markdown(str(fixture)) == expected

    @pytest.mark.parametrize(
        ("fixture", "filename"),
        [(PDF_FIXTURE, "REPORT.PDF"), (DOCX_FIXTURE, "Report.Docx")],
        ids=["pdf", "docx"],
    )
    def test_extension_is_case_insensitive(
        self, tmp_path: Path, fixture: Path, filename: str
    ):
        """Uppercase and mixed-case extensions are accepted."""
        document = tmp_path / filename
        shutil.copyfile(fixture, document)

        result = document_path_to_markdown(str(document))

        assert "Build MCP clients that can connect to any MCP server" in result

    @pytest.mark.parametrize("filename", ["missing.pdf", "missing.docx"])
    def test_missing_file_raises(self, tmp_path: Path, filename: str):
        """A path that does not exist raises FileNotFoundError."""
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown(str(tmp_path / filename))
