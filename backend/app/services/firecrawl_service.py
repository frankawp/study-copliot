import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from typing import Optional
from firecrawl import FirecrawlApp

from app.config import settings


class FirecrawlService:
    """Service for crawling web pages using Firecrawl API."""

    def __init__(self):
        self.app = FirecrawlApp(api_key=settings.firecrawl_api_key)
        self.cache_dir = settings.cache_dir / "documents"
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    def _get_cache_path(self, url: str) -> Path:
        """Generate cache file path based on URL hash."""
        url_hash = hashlib.md5(url.encode()).hexdigest()
        return self.cache_dir / f"{url_hash}.json"

    def _load_from_cache(self, url: str) -> Optional[dict]:
        """Load cached document if exists."""
        cache_path = self._get_cache_path(url)
        if cache_path.exists():
            with open(cache_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return None

    def _save_to_cache(self, url: str, data: dict) -> None:
        """Save document to cache."""
        cache_path = self._get_cache_path(url)
        data["cached_at"] = datetime.now().isoformat()
        with open(cache_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _extract_links(self, markdown_content: str, base_url: str) -> list[str]:
        """Extract links from markdown content."""
        link_pattern = r'\[([^\]]+)\]\(([^)]+)\)'
        matches = re.findall(link_pattern, markdown_content)

        links = []
        for _, href in matches:
            if href.startswith("http"):
                links.append(href)
            elif href.startswith("/"):
                from urllib.parse import urlparse
                parsed = urlparse(base_url)
                full_url = f"{parsed.scheme}://{parsed.netloc}{href}"
                links.append(full_url)

        return list(set(links))

    async def crawl_url(
        self, url: str, use_cache: bool = True, refresh: bool = False
    ) -> dict:
        """
        Crawl a URL and return its content as Markdown.

        Args:
            url: The URL to crawl
            use_cache: Whether to use cached content if available
            refresh: Force refresh the cache

        Returns:
            dict with keys: url, markdown, title, links, cached_at (optional)
        """
        if use_cache and not refresh:
            cached = self._load_from_cache(url)
            if cached:
                return cached

        try:
            # 使用新版firecrawl API (返回Pydantic Document对象)
            result = self.app.scrape(url, formats=["markdown"])

            markdown_content = result.markdown or ""
            metadata = result.metadata
            title = (metadata.title if metadata else None) or "Untitled"

            links = self._extract_links(markdown_content, url)

            data = {
                "url": url,
                "title": title,
                "markdown": markdown_content,
                "links": links,
                "crawled_at": datetime.now().isoformat(),
            }

            if use_cache:
                self._save_to_cache(url, data)

            return data

        except Exception as e:
            raise RuntimeError(f"Failed to crawl URL {url}: {str(e)}")

    async def crawl_multiple(self, urls: list[str], use_cache: bool = True) -> list[dict]:
        """Crawl multiple URLs and return their content."""
        results = []
        for url in urls:
            try:
                result = await self.crawl_url(url, use_cache=use_cache)
                results.append(result)
            except Exception as e:
                results.append({
                    "url": url,
                    "error": str(e),
                    "markdown": None,
                    "links": []
                })
        return results

    def clear_cache(self, url: Optional[str] = None) -> None:
        """Clear cache for a specific URL or all cached documents."""
        if url:
            cache_path = self._get_cache_path(url)
            if cache_path.exists():
                cache_path.unlink()
        else:
            for cache_file in self.cache_dir.glob("*.json"):
                cache_file.unlink()


firecrawl_service = FirecrawlService()
