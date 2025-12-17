from langchain_core.tools import tool

from app.services.firecrawl_service import firecrawl_service


@tool
async def crawl_document(url: str, refresh: bool = False) -> str:
    """
    Crawl a technical documentation page and return its content.

    Use this tool when you need to fetch the content of a documentation URL.
    The content will be returned in Markdown format.

    Args:
        url: The URL of the documentation page to crawl
        refresh: If True, force refresh the cache and re-crawl the page

    Returns:
        The document content in Markdown format, along with related links
    """
    try:
        result = await firecrawl_service.crawl_url(url, use_cache=True, refresh=refresh)

        response = f"""# {result['title']}

## Content
{result['markdown']}

## Related Links
"""
        for link in result['links'][:10]:
            response += f"- {link}\n"

        return response

    except Exception as e:
        return f"Error crawling URL: {str(e)}"
