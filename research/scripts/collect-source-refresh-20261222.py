#!/usr/bin/env python3
"""依使用者2026-12-22授權查核官方來源；只輸出審查artifact，不修改正式資料。"""
from __future__ import annotations
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
HOSTS = {'whdo.gov.taipei', 'data.taipei', 'www-ws.gov.taipei', 'dosw.gov.taipei', 'web.cec.gov.tw', 'eebulletin.cec.gov.tw'}
MAX_BYTES = 20 * 1024 * 1024
SOURCES = [
 ('district-roster-index', 'https://whdo.gov.taipei/News.aspx?n=A3813AE59DE1A842&sms=C4FA84D6D2BF6B59', 'html'),
 ('district-roster-20260714', 'https://www-ws.gov.taipei/Download.ashx?icon=.pdf&n=6JCs6I%2Bv5Y2A56S%2B5Y2A55m85bGV5Y2U5pyD5LiA6Ka96KGoKDExNTA3MTQpLnBkZg%3D%3D&u=LzAwMS9VcGxvYWQvMzE5L3JlbGZpbGUvNjgyMzkvOTY3MzM0Ny9lMDBhYmZkMC05ZGMxLTQ4MGItYTljNS1lZTllMmRjOWYwMjUucGRm', 'pdf'),
 ('city-association-metadata', 'https://data.taipei/dataset/detail?id=e81a07f7-8137-4019-a96f-210a00ef72a3', 'html'),
 ('city-association-resource', 'https://data.taipei/api/frontstage/tpeod/dataset/resource.download?rid=654f0abf-b859-4a1d-8dcd-28c733313c1c', 'csv'),
 ('village-administration', 'https://whdo.gov.taipei/cp.aspx?n=5E840899B0BFD62F', 'html'),
 ('election-announcement-index', 'https://web.cec.gov.tw/mect/article/list/3887', 'html'),
 ('election-winners-page', 'https://web.cec.gov.tw/mect/article/66479', 'html'),
 ('election-announcement-20261204', 'https://web.cec.gov.tw/api/file/d3984486-5235-495b-83ea-82516bab989b.pdf', 'pdf'),
 ('election-winners-20261204', 'https://web.cec.gov.tw/api/file/8264a079-f552-4ba5-9429-dff3d9a8c9ed.pdf', 'pdf'),
 ('bulletin-directory', 'https://eebulletin.cec.gov.tw/?dir=115%2F01%E8%87%BA%E5%8C%97%E5%B8%82%2F03%E6%9D%91%E9%87%8C%E9%95%B7%2F%E8%90%AC%E8%8F%AF%E5%8D%80', 'html'),
 ('community-program-index', 'https://dosw.gov.taipei/News_Content.aspx?n=4D74A45630B280C0&s=E4ACAFC35239E6DC&sms=1B1FA3764C5007FE', 'html'),
]

class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() == 'a':
            value = dict(attrs).get('href')
            if value: self.links.append(value)

class OfficialRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        checked(newurl)
        return super().redirect_request(req, fp, code, msg, headers, urllib.parse.quote(newurl, safe=':/?&=%#+'))

def checked(url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != 'https' or parsed.hostname not in HOSTS or parsed.username or parsed.password:
        raise ValueError('Non-allowlisted official URL')
    return url

def acquire(source, output):
    source_id, url, extension = source
    entry = {'source_id': source_id, 'url': url, 'requested_media_type': extension,
             'accessed_at': datetime.now(timezone.utc).isoformat(), 'document_date': None,
             'status': 'blocked', 'snapshot_file': None, 'sha256': None,
             'review_status': 'pending', 'error': None}
    try:
        checked(url)
        opener = urllib.request.build_opener(OfficialRedirect())
        request_url = urllib.parse.quote(url, safe=':/?&=%#+')
        request = urllib.request.Request(request_url, headers={'User-Agent': 'TaipeiCommunityResearch/2.0 (manual public-source verification)', 'Cache-Control': 'no-cache'})
        with opener.open(request, timeout=30) as response:
            checked(response.url)
            content = response.read(MAX_BYTES + 1)
            if len(content) > MAX_BYTES: raise ValueError('Source exceeds 20 MiB limit')
            if not content: raise ValueError('Empty response')
            content_type = response.headers.get('Content-Type', '')
            if extension == 'pdf' and not content.startswith(b'%PDF-'): raise ValueError('Expected PDF signature missing')
            if extension == 'csv' and (b'<html' in content[:2000].lower() or 'text/html' in content_type): raise ValueError('HTML returned instead of CSV')
            name = f'{source_id}.{extension}'
            (output / name).write_bytes(content)
            entry.update(status='downloaded_not_reviewed', snapshot_file=name,
                         sha256=hashlib.sha256(content).hexdigest(), size_bytes=len(content),
                         final_url=response.url, http_status=response.status, content_type=content_type,
                         http_last_modified=response.headers.get('Last-Modified'))
    except (OSError, ValueError, urllib.error.URLError) as exc:
        entry['error'] = str(exc)
    return entry

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.is_relative_to(ROOT): raise ValueError('Raw review evidence must stay outside repository worktree')
    output.mkdir(parents=True, exist_ok=True)
    sources = list(SOURCES)
    registry = json.loads((ROOT / 'research/sources/wanhua-community-activity-sources.json').read_text())
    for key, source in registry['sources'].items():
        if source['year'] == 2026:
            sources.append(('approval-' + key.lower(), source['url'], 'pdf'))
    with ThreadPoolExecutor(max_workers=3) as pool:
        entries = list(pool.map(lambda source: acquire(source, output), sources))
    directory = next(e for e in entries if e['source_id'] == 'bulletin-directory')
    candidates = []
    if directory['snapshot_file']:
        links = Links(); links.feed((output / directory['snapshot_file']).read_text(encoding='utf-8-sig', errors='replace'))
        for link in links.links:
            url = urllib.parse.urljoin(directory['final_url'], link)
            decoded = urllib.parse.unquote(url)
            if '/115/' in decoded and '/萬華區/' in decoded and decoded.lower().endswith('.pdf'):
                candidates.append(url)
        candidates = sorted(set(candidates))
    if len(candidates) > 60: raise ValueError('Unexpected bulletin count; manual inspection required')
    with ThreadPoolExecutor(max_workers=3) as pool:
        entries.extend(pool.map(lambda item: acquire(item, output), [(f'bulletin-{n:03d}', url, 'pdf') for n, url in enumerate(candidates, 1)]))
    manifest = {'checked_at': datetime.now(timezone.utc).isoformat(), 'purpose': 'manual_source_freshness_check',
                'research_status': 'pending_human_review', 'official_records_overwritten': False,
                'bulletin_links_discovered': len(candidates), 'sources': entries,
                'limitations_zh': '下載成功不等於內容已核對或正式研究完成；文件日期未知仍為null；HTTP Last-Modified不是發布日期。原始檔只放審查artifact，公開資料需另做隱私最小化。'}
    (output / 'source-refresh-manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'sources': len(entries), 'downloaded': sum(e['snapshot_file'] is not None for e in entries),
                      'bulletin_links_discovered': len(candidates),
                      'blocked': [{'source_id': e['source_id'], 'error': e['error']} for e in entries if e['error']]}, ensure_ascii=False, indent=2))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
