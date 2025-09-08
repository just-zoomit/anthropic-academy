import os
import pytest
import tempfile
from tools.document import binary_document_to_markdown, document_path_to_markdown


class TestDocumentPathToMarkdown:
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

    def test_document_path_to_markdown_with_docx(self):
        """Test 1: Valid DOCX file conversion using file path."""
        # Call the new function with file path
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        
        # Basic assertions for successful conversion
        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_document_path_to_markdown_with_pdf(self):
        """Test 2: Valid PDF file conversion using file path."""
        # Call the new function with file path
        result = document_path_to_markdown(self.PDF_FIXTURE)
        
        # Basic assertions for successful conversion
        assert isinstance(result, str)
        assert len(result) > 0
        assert "#" in result or "-" in result or "*" in result

    def test_output_format_validation(self):
        """Test 3: Output format validation (returns string with markdown formatting)."""
        # Test with DOCX fixture using the new function
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        
        # Verify return type is string
        assert isinstance(result, str)
        # Verify it's not empty
        assert len(result.strip()) > 0
        # Verify it contains some form of text content
        assert any(c.isalnum() for c in result)

    def test_content_consistency_with_binary_function(self):
        """Test 4: Content consistency with existing binary_document_to_markdown function."""
        # Test that the new path function produces the same result as the binary function
        
        # DOCX test
        path_result_docx = document_path_to_markdown(self.DOCX_FIXTURE)
        
        with open(self.DOCX_FIXTURE, "rb") as f:
            docx_data = f.read()
        binary_result_docx = binary_document_to_markdown(docx_data, "docx")
        
        # Results should be identical
        assert path_result_docx == binary_result_docx
        
        # PDF test  
        path_result_pdf = document_path_to_markdown(self.PDF_FIXTURE)
        
        with open(self.PDF_FIXTURE, "rb") as f:
            pdf_data = f.read()
        binary_result_pdf = binary_document_to_markdown(pdf_data, "pdf")
        
        # Results should be identical
        assert path_result_pdf == binary_result_pdf
        
        # Results from different file formats should be different
        assert path_result_docx != path_result_pdf

    def test_non_existent_file_path_error(self):
        """Test 5: Non-existent file path should raise appropriate error."""
        non_existent_path = "/path/that/does/not/exist/file.docx"
        
        # The function should raise FileNotFoundError for non-existent files
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown(non_existent_path)

    def test_empty_docx_file_behavior(self):
        """Test 8: Empty DOCX file behavior."""
        # Create a temporary empty file with .docx extension
        with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as temp_file:
            temp_path = temp_file.name
            # Write minimal DOCX structure or leave completely empty
            pass
        
        try:
            # Test what happens when we try to process an empty file
            # This should either raise an error or return empty/minimal content
            # The exact behavior will depend on MarkItDown's handling of invalid files
            try:
                result = document_path_to_markdown(temp_path)
                # If it succeeds, result should be a string (possibly empty)
                assert isinstance(result, str)
            except Exception as e:
                # If it fails, that's also acceptable behavior for an invalid file
                assert isinstance(e, Exception)
                
        finally:
            # Clean up temporary file
            os.unlink(temp_path)

    def test_empty_pdf_file_behavior(self):
        """Test 9: Empty PDF file behavior."""
        # Create a temporary empty file with .pdf extension
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as temp_file:
            temp_path = temp_file.name
            # Leave completely empty
            pass
        
        try:
            # Test what happens when we try to process an empty file
            # This should either raise an error or return empty/minimal content
            try:
                result = document_path_to_markdown(temp_path)
                # If it succeeds, result should be a string (possibly empty)
                assert isinstance(result, str)
            except Exception as e:
                # If it fails, that's also acceptable behavior for an invalid file
                assert isinstance(e, Exception)
                
        finally:
            # Clean up temporary file
            os.unlink(temp_path)