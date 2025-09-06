# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python MCP (Model Context Protocol) server that provides document processing tools. The server uses FastMCP to expose Python functions as tools that can be called by AI assistants for converting and processing various document formats.

## Architecture

**Core Components:**
- `main.py` - MCP server entry point using FastMCP
- `tools/` - Directory containing all tool implementations
- `tests/` - Test suite with fixtures for document processing

**MCP Server Pattern:**
The application follows the FastMCP pattern where:
1. Tools are defined as regular Python functions in the `tools/` directory
2. Functions are registered with the MCP server using `mcp.tool()` decorator
3. The server exposes these functions as callable tools via MCP protocol

## Development Commands

**Environment Setup:**
```bash
# Create and activate virtual environment (if not done)
uv venv
source .venv/bin/activate

# Install in development mode
uv pip install -e .
```

**Running the Server:**
```bash
uv run main.py
```

**Testing:**
```bash
# Run all tests
uv run pytest

# Run specific test file
uv run pytest tests/test_document.py

# Run specific test class/method
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## MCP Tool Development

**Tool Registration:**
Tools are registered in `main.py` using the pattern:
```python
from tools.module_name import function_name
mcp.tool()(function_name)
```

**Tool Function Structure:**
All tool functions must follow this pattern:
```python
from pydantic import Field

def tool_name(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does")
) -> ReturnType:
    """Comprehensive docstring here
    
    Detailed explanation of functionality.
    
    When to use:
    - List specific use cases
    - Explain when NOT to use
    
    Examples:
    >>> tool_name("example", 42)
    expected_output
    """
    # Implementation
```

**Tool Documentation Requirements:**
- Begin with a one-line summary in the docstring
- Provide detailed explanation of functionality
- Include "When to use" section explaining use cases and limitations
- Provide concrete usage examples with expected input/output
- Use `Field` from pydantic for all parameter descriptions

**Current Tools:**
- `add` (tools/math.py) - Simple arithmetic addition
- `binary_document_to_markdown` (tools/document.py) - Document format conversion using MarkItDown

## Dependencies

**Key Libraries:**
- `mcp[cli]==1.8.0` - MCP server framework
- `markitdown[docx,pdf]>=0.1.1` - Document conversion (supports DOCX, PDF)
- `pydantic>=2.11.3` - Data validation and Field annotations
- `pytest>=8.3.5` - Testing framework

## Testing Structure

**Test Fixtures:**
- `tests/fixtures/` contains sample documents (mcp_docs.docx, mcp_docs.pdf)
- Tests use these fixtures to verify document processing functionality

**Test Pattern:**
Tests follow a class-based structure with descriptive method names and include fixture validation to ensure test dependencies exist.
- Always apply appropriate types to functions args