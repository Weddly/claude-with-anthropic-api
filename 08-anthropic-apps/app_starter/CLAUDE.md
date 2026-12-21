# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
uv sync --locked        # Create .venv and install the locked dependencies
uv run main.py          # Start the MCP server (stdio transport)
uv run pytest           # Run all tests
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf  # Run a single test
```

Run these from this directory (`app_starter`): imports such as `from tools.math import add` and the tests rely on it. No linter is configured.

The README installs with `uv pip install -e .`, which ignores `uv.lock`. That can pull in a newer pydantic that breaks the pinned `mcp==1.8.0` (`ImportError: cannot import name 'eval_type_backport'`). If you see that error, run `uv sync --locked`.

## Architecture

An MCP server that exposes document conversion and processing tools to AI assistants.

- `main.py` creates the `FastMCP("docs")` server and registers every tool.
- `tools/` holds the implementations as plain Python functions with no dependency on the server, so tests import and call them directly.
- `tests/fixtures/` holds sample DOCX and PDF files for conversion tests.

A function in `tools/` is not available to clients until `main.py` registers it. Currently `add` and `document_path_to_markdown` are registered. `binary_document_to_markdown` in `tools/document.py` is a tested helper built on `markitdown`; `document_path_to_markdown` uses it, but it is not exposed as a tool itself.

## Code style

- Always apply appropriate types to function args.

## Defining MCP tools

1. Write the tool as a plain function in a module under `tools/`.
2. Import it in `main.py` and register it there, rather than using the decorator form in the tool module:

   ```python
   mcp.tool()(my_function)
   ```

### Parameters

Describe every parameter with `Field` from pydantic, and annotate parameter and return types:

```python
from pydantic import Field


def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """Comprehensive docstring here"""
    # Implementation
```

`Field(description=...)` without a default means the parameter is required for MCP clients. In a direct Python call, such as a test, an omitted argument silently becomes a `FieldInfo` object instead of raising an error, so pass every argument explicitly. For an optional parameter, use `Field(default=..., description=...)`.

### Descriptions

The docstring is the tool description the AI assistant sees. It should:

- Begin with a one-line summary
- Provide a detailed explanation of functionality
- Explain when to use (and not use) the tool
- Include usage examples with expected input and output

See `add` in `tools/math.py` for the layout (summary, details, `When to use:`, `Examples:`).
