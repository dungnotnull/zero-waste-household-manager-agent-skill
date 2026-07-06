#!/usr/bin/env python3
"""
knowledge_updater.py — Self-updating knowledge pipeline for Skill #237
Zero-waste Household Lifestyle Manager

Uses crawl4ai to fetch latest zero-waste research, news, and product updates
from authoritative sources and appends them to SECOND-KNOWLEDGE-BRAIN.md.

Schedule: Weekly (recommended: Monday 06:00 local time)
Usage:
    python knowledge_updater.py                  # Full weekly update (all sources)
    python knowledge_updater.py --source zwia    # Update single source
    python knowledge_updater.py --dry-run        # Preview without writing
    python knowledge_updater.py --test           # Test connectivity only
"""

import asyncio
import hashlib
import json
import logging
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional
import argparse

# ── Optional imports (graceful degradation if not installed) ──────────────────
try:
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
    CRAWL4AI_AVAILABLE = True
except ImportError:
    CRAWL4AI_AVAILABLE = False
    logging.warning("crawl4ai not installed. Install with: pip install crawl4ai")

try:
    import httpx
    HTTPX_AVAILABLE = True
except ImportError:
    HTTPX_AVAILABLE = False

# ── Configuration ─────────────────────────────────────────────────────────────

SKILL_DIR = Path(__file__).parent.parent
KNOWLEDGE_BRAIN_PATH = SKILL_DIR / "SECOND-KNOWLEDGE-BRAIN.md"
URL_CACHE_PATH = Path(__file__).parent / ".url_cache.json"
LOG_PATH = Path(__file__).parent / "knowledge_updater.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_PATH),
        logging.StreamHandler(sys.stdout),
    ],
)
logger = logging.getLogger(__name__)

# ── Source Configuration ──────────────────────────────────────────────────────

SOURCES = [
    {
        "name": "ZWIA Blog",
        "short_name": "zwia",
        "url": "https://zwia.org/blog/",
        "method": "crawl4ai",
        "frequency_days": 7,
        "keywords": ["zero-waste", "household", "diversion", "standard", "certification", "landfill"],
        "type": "news",
    },
    {
        "name": "GoZeroWaste Blog",
        "short_name": "gozerowaste",
        "url": "https://www.gozerowaste.com/blog/",
        "method": "crawl4ai",
        "frequency_days": 7,
        "keywords": ["zero-waste", "plastic-free", "household", "diy", "alternatives", "composting"],
        "type": "guides",
    },
    {
        "name": "Ellen MacArthur Foundation Publications",
        "short_name": "emf",
        "url": "https://ellenmacarthurfoundation.org/resources/publications",
        "method": "fetch",
        "frequency_days": 7,
        "keywords": ["circular economy", "household", "plastic", "food waste", "regenerate"],
        "type": "research",
    },
    {
        "name": "Treehugger Zero Waste",
        "short_name": "treehugger",
        "url": "https://www.treehugger.com/zero-waste-4858994",
        "method": "crawl4ai",
        "frequency_days": 7,
        "keywords": ["zero-waste", "plastic alternatives", "composting", "recycling", "DIY"],
        "type": "news",
    },
    {
        "name": "Earth911 News",
        "short_name": "earth911",
        "url": "https://earth911.com/news/",
        "method": "crawl4ai",
        "frequency_days": 7,
        "keywords": ["recycling", "household waste", "plastic alternatives", "composting", "zero waste"],
        "type": "news",
    },
    {
        "name": "Journal of Cleaner Production (RSS)",
        "short_name": "jcp",
        "url": "https://rss.sciencedirect.com/publication/science/09596526",
        "method": "fetch",
        "frequency_days": 7,
        "keywords": ["zero waste", "household", "food waste", "circular economy", "life cycle", "plastic"],
        "type": "academic",
    },
    {
        "name": "Zero Waste Home Blog",
        "short_name": "zerowastehome",
        "url": "https://www.zerowastehome.com/blog/",
        "method": "fetch",
        "frequency_days": 30,
        "keywords": ["5R", "refuse reduce reuse recycle rot", "household", "DIY", "zero waste"],
        "type": "guides",
    },
    {
        "name": "Litterless Bulk Store Directory",
        "short_name": "litterless",
        "url": "https://www.litterless.com/where-to-shop",
        "method": "fetch",
        "frequency_days": 30,
        "keywords": ["bulk store", "package-free", "zero-waste shop", "refill"],
        "type": "directory",
    },
]

# Relevance keywords for scoring (domain-specific)
DOMAIN_KEYWORDS = [
    "zero waste", "zero-waste", "zero-waste home", "circular economy",
    "plastic-free", "package-free", "food waste", "composting", "worm bin",
    "bokashi", "upcycling", "repair café", "bulk store", "refill", "beeswax",
    "sustainable household", "ZWIA", "R-hierarchy", "life cycle assessment",
    "single-use plastic", "plastic alternatives", "root-to-stem", "FIFO",
    "vermicomposting", "reusable", "shampoo bar", "safety razor", "cloth napkin",
]

# ── URL Cache Management ──────────────────────────────────────────────────────

def load_url_cache() -> set:
    """Load previously seen URL hashes from cache file."""
    if URL_CACHE_PATH.exists():
        try:
            with open(URL_CACHE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                return set(data.get("hashes", []))
        except (json.JSONDecodeError, KeyError):
            logger.warning("URL cache corrupted; starting fresh.")
    return set()


def save_url_cache(hashes: set) -> None:
    """Persist URL hashes to cache file."""
    with open(URL_CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump({"hashes": list(hashes), "last_updated": datetime.now().isoformat()}, f, indent=2)


def url_hash(url: str) -> str:
    """Normalize URL and return SHA-256 hash for deduplication."""
    # Normalize: strip query params, trailing slash, www prefix
    url = re.sub(r'\?.*$', '', url)          # strip query params
    url = url.rstrip('/')                    # strip trailing slash
    url = re.sub(r'^https?://www\.', 'https://', url)  # normalize www
    return hashlib.sha256(url.encode()).hexdigest()[:16]


# ── Relevance Scoring ─────────────────────────────────────────────────────────

def compute_relevance_score(text: str, source_keywords: list) -> float:
    """
    Score 0.0–1.0 based on:
    - Domain keyword density (40%)
    - Source-specific keyword match (60%)
    """
    text_lower = text.lower()

    # Domain keyword score
    domain_hits = sum(1 for kw in DOMAIN_KEYWORDS if kw.lower() in text_lower)
    domain_score = min(domain_hits / max(len(DOMAIN_KEYWORDS) * 0.3, 1), 1.0)

    # Source keyword score
    source_hits = sum(1 for kw in source_keywords if kw.lower() in text_lower)
    source_score = min(source_hits / max(len(source_keywords), 1), 1.0)

    return round(0.4 * domain_score + 0.6 * source_score, 3)


def compute_recency_score(pub_date: Optional[datetime]) -> float:
    """Exponential decay: 1.0 today, 0.5 at 90 days, 0.0 after 365 days."""
    if pub_date is None:
        return 0.5  # Unknown date: neutral score
    days_old = (datetime.now() - pub_date).days
    if days_old < 0:
        days_old = 0
    return round(max(0.0, 1.0 - (days_old / 365.0)), 3)


def compute_final_score(relevance: float, recency: float) -> float:
    """Combined score: relevance × 0.6 + recency × 0.4."""
    return round(relevance * 0.6 + recency * 0.4, 3)


# ── Content Parsing ───────────────────────────────────────────────────────────

def extract_articles_from_markdown(markdown: str, source_url: str) -> list[dict]:
    """
    Parse crawl4ai markdown output to extract article candidates.
    Looks for patterns: headings, links, date patterns.
    """
    articles = []
    current_date = datetime.now()

    # Split on heading patterns (h1, h2, h3 in markdown)
    sections = re.split(r'\n#{1,3} ', markdown)

    for section in sections[1:]:  # Skip intro section
        lines = section.strip().split('\n')
        if not lines:
            continue

        title = lines[0].strip().rstrip('#').strip()
        body = '\n'.join(lines[1:10])  # First 10 lines as summary

        # Skip very short titles or navigation elements
        if len(title) < 20 or len(title) > 200:
            continue

        # Try to find a URL in this section
        url_match = re.search(r'\[.*?\]\((https?://[^\)]+)\)', section)
        article_url = url_match.group(1) if url_match else source_url

        # Try to find a date
        date_match = re.search(
            r'(\d{4}[-/]\d{1,2}[-/]\d{1,2})|'
            r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*\s+\d{1,2},?\s+\d{4}',
            section, re.IGNORECASE
        )
        pub_date = None
        if date_match:
            try:
                date_str = date_match.group(0)
                # Try ISO format first
                for fmt in ('%Y-%m-%d', '%Y/%m/%d', '%B %d, %Y', '%B %d %Y', '%b %d, %Y'):
                    try:
                        pub_date = datetime.strptime(date_str, fmt)
                        break
                    except ValueError:
                        continue
            except Exception:
                pass

        # Truncate summary
        summary = ' '.join(body.split())[:300]

        articles.append({
            "title": title,
            "url": article_url,
            "summary": summary,
            "pub_date": pub_date,
        })

    return articles[:20]  # Cap at 20 articles per source


def parse_rss_feed(xml_content: str, source_url: str) -> list[dict]:
    """Parse RSS/Atom feed XML to extract articles."""
    articles = []

    # Simple regex-based RSS parsing (avoids lxml dependency)
    items = re.findall(r'<item>(.*?)</item>', xml_content, re.DOTALL)
    if not items:
        items = re.findall(r'<entry>(.*?)</entry>', xml_content, re.DOTALL)

    for item in items[:15]:
        title_match = re.search(r'<title[^>]*><!\[CDATA\[(.*?)\]\]></title>|<title[^>]*>(.*?)</title>', item, re.DOTALL)
        link_match = re.search(r'<link[^>]*>(https?://[^<]+)</link>|<link href="(https?://[^"]+)"', item)
        date_match = re.search(r'<pubDate>(.*?)</pubDate>|<published>(.*?)</published>|<updated>(.*?)</updated>', item)
        desc_match = re.search(r'<description[^>]*><!\[CDATA\[(.*?)\]\]></description>|<description[^>]*>(.*?)</description>', item, re.DOTALL)

        if not title_match:
            continue

        title = (title_match.group(1) or title_match.group(2) or '').strip()
        url = source_url
        if link_match:
            url = (link_match.group(1) or link_match.group(2) or source_url).strip()

        pub_date = None
        if date_match:
            date_str = (date_match.group(1) or date_match.group(2) or date_match.group(3) or '').strip()
            for fmt in ('%a, %d %b %Y %H:%M:%S %z', '%Y-%m-%dT%H:%M:%S%z', '%Y-%m-%dT%H:%M:%SZ'):
                try:
                    pub_date = datetime.strptime(date_str[:25], fmt).replace(tzinfo=None)
                    break
                except ValueError:
                    continue

        summary = ''
        if desc_match:
            raw_desc = (desc_match.group(1) or desc_match.group(2) or '').strip()
            # Strip HTML tags
            summary = re.sub(r'<[^>]+>', '', raw_desc)[:300]

        articles.append({
            "title": title,
            "url": url,
            "summary": summary,
            "pub_date": pub_date,
        })

    return articles


# ── Knowledge Brain Formatting ────────────────────────────────────────────────

def format_crawl_entry(
    source_name: str,
    title: str,
    url: str,
    pub_date: Optional[datetime],
    summary: str,
    relevance_score: float,
    final_score: float,
    keywords_matched: list[str],
    crawl_date: datetime,
) -> str:
    """Format a single crawl entry for appending to SECOND-KNOWLEDGE-BRAIN.md."""
    date_str = crawl_date.strftime('%Y-%m-%d')
    pub_str = pub_date.strftime('%Y-%m-%d') if pub_date else "Unknown"

    kw_str = ', '.join(keywords_matched[:5]) if keywords_matched else 'none'

    return f"""
### [CRAWL-{date_str}] {source_name}
- **Title:** {title}
- **URL:** {url}
- **Published:** {pub_str}
- **Summary:** {summary}
- **Relevance Score:** {relevance_score:.3f} | Final Score: {final_score:.3f}
- **Keywords matched:** {kw_str}
"""


def append_to_knowledge_brain(entries: list[str], crawl_date: datetime, source_count: int) -> None:
    """Append new entries to SECOND-KNOWLEDGE-BRAIN.md under a crawl updates section."""
    if not entries:
        logger.info("No new entries to append.")
        return

    if not KNOWLEDGE_BRAIN_PATH.exists():
        logger.error(f"SECOND-KNOWLEDGE-BRAIN.md not found at {KNOWLEDGE_BRAIN_PATH}")
        return

    with open(KNOWLEDGE_BRAIN_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Check if "## 7. Crawl Updates" section exists; if not, append it
    crawl_section_header = "## 7. Crawl Updates"
    if crawl_section_header not in content:
        content += f"\n\n---\n\n{crawl_section_header}\n\n"

    # Append new entries
    date_str = crawl_date.strftime('%Y-%m-%d')
    batch_header = f"\n#### Batch: {date_str} ({len(entries)} entries from {source_count} sources)\n"
    new_content = content + batch_header + '\n'.join(entries)

    with open(KNOWLEDGE_BRAIN_PATH, "w", encoding="utf-8") as f:
        f.write(new_content)

    logger.info(f"Appended {len(entries)} entries to SECOND-KNOWLEDGE-BRAIN.md")


def update_knowledge_log(entries_added: int, sources_crawled: int, crawl_date: datetime) -> None:
    """Update the Knowledge Update Log table in SECOND-KNOWLEDGE-BRAIN.md."""
    if not KNOWLEDGE_BRAIN_PATH.exists():
        return

    with open(KNOWLEDGE_BRAIN_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    date_str = crawl_date.strftime('%Y-%m-%d')
    new_log_row = f"| {date_str} | Automated crawl ({sources_crawled} sources) | {entries_added} | Weekly scheduled run |"

    # Find the Knowledge Update Log table and append the new row
    log_pattern = r'(\| Date \| Source \| Entries Added \| Notes \|\n\|[-\s|]+\|\n)(.*?)(\n\n---|\n\n##|$)'

    def add_log_row(m):
        return m.group(1) + m.group(2) + new_log_row + '\n' + m.group(3)

    updated_content = re.sub(log_pattern, add_log_row, content, flags=re.DOTALL)

    if updated_content != content:
        with open(KNOWLEDGE_BRAIN_PATH, "w", encoding="utf-8") as f:
            f.write(updated_content)
        logger.info(f"Updated Knowledge Update Log: {entries_added} entries added.")
    else:
        logger.warning("Could not locate Knowledge Update Log table to update.")


# ── Fetching ──────────────────────────────────────────────────────────────────

async def fetch_with_crawl4ai(url: str) -> Optional[str]:
    """Fetch page content using crawl4ai and return as markdown."""
    if not CRAWL4AI_AVAILABLE:
        logger.warning(f"crawl4ai unavailable; skipping {url}")
        return None
    try:
        config = CrawlerRunConfig(
            word_count_threshold=50,
            exclude_external_links=True,
            remove_overlay_elements=True,
        )
        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(url=url, config=config)
            if result.success:
                return result.markdown
            else:
                logger.warning(f"crawl4ai failed for {url}: {result.error_message}")
                return None
    except Exception as e:
        logger.error(f"crawl4ai exception for {url}: {e}")
        return None


async def fetch_with_httpx(url: str) -> Optional[str]:
    """Fetch page content using httpx as fallback."""
    if not HTTPX_AVAILABLE:
        logger.warning(f"httpx unavailable; skipping {url}")
        return None
    try:
        async with httpx.AsyncClient(follow_redirects=True, timeout=30.0) as client:
            headers = {"User-Agent": "ZeroWasteKnowledgeUpdater/1.0 (educational research bot)"}
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.text
    except Exception as e:
        logger.error(f"httpx fetch failed for {url}: {e}")
        return None


async def fetch_source(source: dict) -> Optional[str]:
    """Fetch a source using the configured method, with fallback."""
    url = source["url"]
    method = source.get("method", "crawl4ai")

    if method == "crawl4ai":
        content = await fetch_with_crawl4ai(url)
        if content is None:
            logger.info(f"Falling back to httpx for {url}")
            content = await fetch_with_httpx(url)
    else:  # method == "fetch"
        content = await fetch_with_httpx(url)
        if content is None and CRAWL4AI_AVAILABLE:
            logger.info(f"Falling back to crawl4ai for {url}")
            content = await fetch_with_crawl4ai(url)

    return content


# ── Main Update Logic ─────────────────────────────────────────────────────────

async def process_source(source: dict, url_cache: set, dry_run: bool = False) -> tuple[list[str], set]:
    """Fetch, parse, score, deduplicate, and format entries from one source."""
    logger.info(f"Processing: {source['name']} ({source['url']})")
    new_entries = []
    new_hashes = set()

    content = await fetch_source(source)
    if not content:
        logger.warning(f"No content fetched from {source['name']}")
        return new_entries, new_hashes

    # Parse articles
    if source.get("type") == "academic" or "rss" in source["url"] or source["url"].endswith(".xml"):
        articles = parse_rss_feed(content, source["url"])
    else:
        articles = extract_articles_from_markdown(content, source["url"])

    logger.info(f"  Found {len(articles)} candidate articles")

    crawl_date = datetime.now()

    for article in articles:
        # Deduplication
        h = url_hash(article["url"])
        if h in url_cache or h in new_hashes:
            logger.debug(f"  Skipping duplicate: {article['title'][:60]}")
            continue

        # Relevance scoring
        text_for_scoring = f"{article['title']} {article['summary']}"
        relevance = compute_relevance_score(text_for_scoring, source["keywords"])
        recency = compute_recency_score(article["pub_date"])
        final_score = compute_final_score(relevance, recency)

        # Minimum score threshold
        if final_score < 0.2:
            logger.debug(f"  Low score ({final_score:.2f}): {article['title'][:60]}")
            continue

        # Identify matched keywords for reporting
        text_lower = text_for_scoring.lower()
        matched_kw = [kw for kw in DOMAIN_KEYWORDS if kw.lower() in text_lower]

        entry = format_crawl_entry(
            source_name=source["name"],
            title=article["title"],
            url=article["url"],
            pub_date=article["pub_date"],
            summary=article["summary"] or "No summary available.",
            relevance_score=relevance,
            final_score=final_score,
            keywords_matched=matched_kw,
            crawl_date=crawl_date,
        )

        new_entries.append(entry)
        new_hashes.add(h)
        logger.info(f"  + New entry (score={final_score:.2f}): {article['title'][:70]}")

    logger.info(f"  => {len(new_entries)} new entries from {source['name']}")
    return new_entries, new_hashes


async def run_update(source_filter: Optional[str] = None, dry_run: bool = False, test_mode: bool = False):
    """Main update loop: process all (or filtered) sources."""
    logger.info("=" * 60)
    logger.info(f"Zero-waste Knowledge Updater — {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    logger.info(f"Knowledge Brain: {KNOWLEDGE_BRAIN_PATH}")
    logger.info(f"Dry run: {dry_run} | Test mode: {test_mode}")
    logger.info("=" * 60)

    if test_mode:
        logger.info("TEST MODE: Checking source connectivity only.")
        for source in SOURCES:
            content = await fetch_source(source)
            status = "OK" if content else "FAILED"
            logger.info(f"  [{status}] {source['name']} ({len(content or '')} chars)")
        return

    url_cache = load_url_cache()
    logger.info(f"Loaded {len(url_cache)} existing URL hashes from cache.")

    # Filter sources if requested
    sources_to_run = SOURCES
    if source_filter:
        sources_to_run = [s for s in SOURCES if s["short_name"] == source_filter]
        if not sources_to_run:
            logger.error(f"Source '{source_filter}' not found. Available: {[s['short_name'] for s in SOURCES]}")
            return

    all_new_entries = []
    all_new_hashes = set()

    for source in sources_to_run:
        entries, hashes = await process_source(source, url_cache | all_new_hashes, dry_run)
        all_new_entries.extend(entries)
        all_new_hashes.update(hashes)

    logger.info(f"\nTotal new entries: {len(all_new_entries)} from {len(sources_to_run)} sources")

    if dry_run:
        logger.info("DRY RUN: No changes written to SECOND-KNOWLEDGE-BRAIN.md")
        for i, entry in enumerate(all_new_entries[:5], 1):
            logger.info(f"  Sample entry {i}: {entry[:200]}...")
        return

    if all_new_entries:
        crawl_date = datetime.now()
        append_to_knowledge_brain(all_new_entries, crawl_date, len(sources_to_run))
        update_knowledge_log(len(all_new_entries), len(sources_to_run), crawl_date)

        # Persist new hashes
        url_cache.update(all_new_hashes)
        save_url_cache(url_cache)
        logger.info(f"URL cache updated: {len(url_cache)} total hashes.")
    else:
        logger.info("No new entries to add. Knowledge base is current.")

    logger.info("Update complete.")


# ── Entry Point ───────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Zero-waste Household Manager — Knowledge Base Updater (Skill #237)"
    )
    parser.add_argument(
        "--source",
        type=str,
        help=f"Update a single source by short name. Options: {[s['short_name'] for s in SOURCES]}",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview new entries without writing to SECOND-KNOWLEDGE-BRAIN.md",
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Test connectivity to all sources without fetching or writing",
    )
    args = parser.parse_args()

    asyncio.run(run_update(
        source_filter=args.source,
        dry_run=args.dry_run,
        test_mode=args.test,
    ))


if __name__ == "__main__":
    main()


# ── Cron Setup (Reference) ────────────────────────────────────────────────────
# Add to crontab for weekly execution:
#   0 6 * * 1 /usr/bin/python3 /path/to/skill_adv/237/tools/knowledge_updater.py >> /path/to/skill_adv/237/tools/cron.log 2>&1
#
# Windows Task Scheduler:
#   Action: python.exe D:\Dungchan\skill_adv\237\tools\knowledge_updater.py
#   Trigger: Weekly, Monday 06:00
#
# Dependencies:
#   pip install crawl4ai httpx
#   crawl4ai-setup  # First-time browser setup for crawl4ai
