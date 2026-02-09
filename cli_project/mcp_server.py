from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document given its name."
)
def read_doc_contents(doc_name: str = Field(description="The name of the document to read")) -> str:
    """
    Read the contents of a document given its name.

    Args:
        doc_name (str): The name of the document to read.

    Returns:
        str: The contents of the document.
    """
    return docs.get(doc_name, "Document not found.")

@mcp.tool(
    name="edit_doc_contents",
    description="Edit the contents of a document given its name and new content."
)
def edit_doc_contents(doc_name: str = Field(description="The name of the document to edit"), new_content: str = Field(description="The new content for the document")) -> str:
    """
    Edit the contents of a document given its name and new content.

    Args:
        doc_name (str): The name of the document to edit.
        new_content (str): The new content for the document.

    Returns:
        str: A message indicating whether the document was updated or not found.
    """
    if doc_name in docs:
        docs[doc_name] = new_content
        return f"Document '{doc_name}' updated successfully."
    else:
        return "Document not found."

@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    """
    List all document names.

    Returns:
        list[str]: A list of document names.
    """
    return list(docs.keys())
# TODO: Write a resource to return the contents of a particular doc
@mcp.resource(
    "docs://documents/{doc_name}",
    mime_type="text/plain"
)
def get_doc_contents(doc_name: str) -> str:
    """
    Get the contents of a particular document.

    Args:
        doc_name (str): The name of the document to retrieve.

    Returns:
        str: The contents of the document or a not found message.
    """
    return docs.get(doc_name, "Document not found.")

# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
