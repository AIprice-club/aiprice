#!/usr/bin/env python3
"""从 aiprice.club 读当天的卡网报价和官方订阅价，生成 README 和 data/ 下的 CSV、JSON。

只用标准库，GitHub Actions 每天跑一次（见 .github/workflows/update.yml），本地也可以直接运行：

    python3 scripts/update.py

必需的数据源只有 https://aiprice.club/llms.txt；其余几个地址（官方价地区数、QQ 群、姊妹站规模）
读不到时只是少显示一项，不会让脚本失败。
"""
from __future__ import annotations

import csv
import gzip
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

SITE = 'https://aiprice.club'
SOURCE = f'{SITE}/llms.txt'
OFFICIAL_MD = f'{SITE}/md/official-price.md'
QQ_JSON = f'{SITE}/api/community/qq.json'
TOKENPRICE_LLMS = 'https://tokenprice.cc/llms.txt'

REPO = 'AIprice-club/aiprice'
MCP_REPO = 'AIprice-club/aiprice-mcp'
TOKENPRICE_REPO = 'tokenprice-cc/ai-coding-prices'
SCREENSHOT_DATE = '2026-12-18'  # assets/ 下截图的拍摄日期（北京时间），重新截图时一起改

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
BEIJING = timezone(timedelta(hours=8))
UA = 'aiprice-github-sync/1.1 (+https://github.com/AIprice-club/aiprice)'

LINK_ROW = re.compile(r'^\|\s*\[(?P<name>[^\]]+)\]\((?P<url>https://aiprice\.club/[^)]+)\)\s*\|(?P<rest>.*)\|\s*$')


# ---------- 取数 ----------

def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip'})
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = resp.read()
        if resp.headers.get('Content-Encoding') == 'gzip':
            body = gzip.decompress(body)
        return body.decode('utf-8')


def fetch_optional(url: str) -> str | None:
    try:
        return fetch(url)
    except Exception as exc:  # 可选数据源，失败只记日志
        print(f'跳过 {url}：{exc}', file=sys.stderr)
        return None


def section(text: str, heading: str) -> list[str]:
    """取 `## heading` 到下一个 `## ` 之间的行。"""
    wanted = re.sub(r'\s+', '', heading)
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith('## ') and re.sub(r'\s+', '', line[3:]).startswith(wanted):
            out = []
            for rest in lines[i + 1:]:
                if rest.startswith('## '):
                    break
                out.append(rest)
            return out
    raise SystemExit(f'llms.txt 里找不到“{heading}”一节，页面格式可能变了')


def table_rows(lines: list[str]) -> list[dict]:
    rows = []
    for line in lines:
        m = LINK_ROW.match(line.strip())
        if not m:
            continue
        cells = [c.strip() for c in m['rest'].split('|')]
        rows.append({'name': m['name'], 'url': m['url'], 'cells': cells})
    return rows


def to_number(value: str) -> str:
    return value.replace('¥', '').replace(',', '').strip()


def parse(text: str) -> dict:
    facts = '\n'.join(section(text, '关键事实'))
    scale = re.search(r'([\d,]+)\s*家卡网店铺、\s*([\d,]+)\s*条', facts)
    stamp = re.search(r'数据时间[：:]\s*(\S+)', facts)
    if not scale or not stamp:
        raise SystemExit('关键事实里找不到店铺数或数据时间')
    at = datetime.fromisoformat(stamp.group(1).replace('Z', '+00:00')).astimezone(BEIJING)

    kawang = []
    seen = set()
    heading = re.search(r'^##\s+当前卡网\s*(参考价|最低价)', text, re.M)
    if not heading:
        raise SystemExit('找不到当前卡网参考价或最低价，不更新')
    label = heading.group(1)
    lines = section(text, '当前卡网' + label)
    if not any(re.match(rf'^\|\s*商品\s*\|\s*{label}\s*\|\s*店铺数\s*\|\s*有货报价\s*\|', line.strip()) for line in lines):
        raise SystemExit('卡网表头与价格口径不符，不更新')
    for row in table_rows(lines):
        price, shops, offers = row['cells'][:3]
        if row['url'] in seen:  # 同一页面出现两行时只留第一行，避免自相矛盾
            print(f"丢弃重复行：{row['name']} {price} -> {row['url']}", file=sys.stderr)
            continue
        seen.add(row['url'])
        kawang.append({'name': row['name'], 'url': row['url'], 'price': price,
                       'shops': shops, 'offers': offers})

    official = []
    for row in table_rows(section(text, '官方订阅价格')):
        us, cheapest, regions = row['cells'][:3]
        official.append({'name': row['name'], 'url': row['url'], 'us': us,
                         'cheapest': cheapest, 'regions': regions})

    if len(kawang) < 10 or len(official) < 5:
        raise SystemExit(f'表格行数太少（卡网 {len(kawang)}、官方 {len(official)}），不更新')
    return {'shops': scale.group(1), 'offers': scale.group(2), 'at': at,
            'kawang': kawang, 'official': official, 'label': label,
            'kind': 'reference' if label == '参考价' else 'lowest'}


def parse_official_scale(text: str | None) -> dict:
    """官方价总览页里的“N 个国家和地区”“共 N 条”。"""
    if not text:
        return {}
    out = {}
    m = re.search(r'在 ([\d,]+) 个国家和地区', text)
    if m:
        out['regions'] = m.group(1)
    m = re.search(r'共 ([\d,]+) 条', text)
    if m:
        out['entries'] = m.group(1)
    return out


def parse_qq(text: str | None) -> dict | None:
    if not text:
        return None
    try:
        info = json.loads(text)
    except ValueError:
        return None
    number = str(info.get('groupNumber') or '').strip()
    url = str(info.get('joinUrl') or '').strip()
    if not info.get('enabled') or not number.isdigit() or not url.startswith('https://'):
        return None
    group = re.search(r'([0-9一二三四五六七八九十]+)\s*群', str(info.get('title') or ''))
    label = f'QQ {group[1]}群' if group else 'QQ 群'
    return {'number': number, 'url': url, 'label': label}


def mcp_published() -> bool:
    """aiprice-mcp 仓库公开、package.json 带 bin 时才在 README 里介绍它，
    否则访客会点到 404，npx -y github:... 也装不上。"""
    text = fetch_optional(f'https://raw.githubusercontent.com/{MCP_REPO}/HEAD/package.json')
    if not text:
        return False
    try:
        return bool(json.loads(text).get('bin'))
    except ValueError:
        return False


def parse_tokenprice(text: str | None) -> str | None:
    if not text:
        return None
    m = re.search(r'收录 ([\d,]+) 家在线 API 中转站', text)
    return m.group(1) if m else None


# ---------- 写数据文件 ----------

def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def append_history(path: Path, header: list[str], day: str, rows: list[list[str]]) -> None:
    """同一天重复运行时替换当天的行，历史行原样保留。"""
    kept = []
    if path.exists():
        with path.open(newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader, None)
            kept = [r for r in reader if r and r[0] != day]
    write_csv(path, header, kept + rows)


def as_number(value: str):
    """CSV 里的数字字符串转成 JSON 数字；转不了就原样返回，空串返回 None。"""
    value = value.strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        pass
    try:
        return float(value)
    except ValueError:
        return value


def write_json(path: Path, at: datetime, header: list[str], rows: list[list[str]], numeric: set[str]) -> None:
    items = [{k: (as_number(v) if k in numeric else v) for k, v in zip(header, row)} for row in rows]
    doc = {
        'source': f'{SITE}/',
        'license': 'CC BY-NC 4.0（署名 AI价网，https://aiprice.club/；仅限非商业使用）',
        'licenseUrl': 'https://creativecommons.org/licenses/by-nc/4.0/',
        'updated_at': at.isoformat(timespec='seconds'),
        'count': len(items),
        'fields': header,
        'items': items,
    }
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def cny_from_cheapest(text: str) -> str:
    m = re.search(r'约 ¥([\d,.]+)', text)
    return m.group(1).replace(',', '') if m else ''


# ---------- docs/ 下的分页 ----------

DOCS = ROOT / 'docs'
# 只给 AI 会员做分页；邮箱、接码、虚拟卡这些不做
AI_SLUG = re.compile(r'^(gpt|claude|gemini|grok|supergrok|cursor|copilot|muse)')


def slug_of(url: str) -> str:
    return url.rstrip('/').rsplit('/', 1)[-1]


def page_text(md: str | None, live: str, more: str, back: str) -> str | None:
    """网站的 Markdown 版加上实时页链接和返回链接；内容不对（不是 Markdown、太短）返回 None。"""
    if not md or not md.startswith('# ') or len(md) < 400:
        return None
    title, _, body = md.partition('\n')
    body = re.sub(r'https://aiprice\.club/md/([\w/-]+)\.md', r'https://aiprice.club/\1', body)
    if '/market/category/' in live:  # 店名里偶尔带着店铺网址；仓库只放数据，不放店铺链接
        body = re.sub(r'https?://(?!aiprice\.club)[^\s（）()，。、]+', '', body)
    return f'{title}\n\n**[{more}]({live})** · {back}\n{body.rstrip()}\n\n---\n\n**[{more}]({live})** · {back}\n'


def write_page(path: Path, text: str | None) -> bool:
    """写一页；这次没取到就保留上一份。返回这一页现在有没有。"""
    if text:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
    return path.exists()


def write_pages(d: dict) -> dict:
    """每个 AI 会员一页卡网价、每个官方套餐一页各国价（中文和英文）。返回写好的页面：{'kawang': {slug}, 'official': {slug}, 'en': {slug}}"""
    done: dict[str, set] = {'kawang': set(), 'official': set(), 'en': set()}
    jobs = [('kawang', r['url'], f'{SITE}/md/market/category/{slug_of(r["url"])}.md') for r in d['kawang'] if AI_SLUG.match(slug_of(r['url']))]
    jobs += [('official', r['url'], f'{SITE}/md/official-price/{slug_of(r["url"])}.md') for r in d['official']]
    jobs += [('en', f'{SITE}/en/official-price/{slug_of(r["url"])}', f'{SITE}/md/en/official-price/{slug_of(r["url"])}.md') for r in d['official']]
    labels = {
        'kawang': ('看实时价格和全部店铺', '[返回总表](../../README.md)'),
        'official': ('看全部国家和地区的实时价格', '[返回总表](../../README.md)'),
        'en': ('See live prices for every country', '[Back to overview](../../README.en.md)'),
    }
    for kind, live, source in jobs:
        slug = slug_of(live)
        more, back = labels[kind]
        if write_page(DOCS / kind / f'{slug}.md', page_text(fetch_optional(source), live, more, back)):
            done[kind].add(slug)
        time.sleep(0.5)
    return done


def readme_en(d: dict, pages: dict) -> str | None:
    """英文首页：各套餐最便宜的国家。表格取自网站的英文总览页。"""
    md = fetch_optional(f'{SITE}/md/en/official-price.md')
    if not md or not md.startswith('# '):
        return None
    rows = []
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        m = re.search(r'/md/en/official-price/([\w-]+)\.md', line)
        if len(cells) < 7 or not m:
            continue
        slug = m.group(1)
        detail = f'[details](docs/en/{slug}.md)' if slug in pages['en'] else ''
        rows.append(f'| [{cells[0]}]({SITE}/en/official-price/{slug}) | {cells[1]} | {cells[2]} | {cells[3]} | {cells[4]} | {cells[5]} | {detail} |')
    if len(rows) < 5:
        return None
    title = md.splitlines()[0][2:].strip()
    lead = next((p for p in md.split('\n\n') if p.startswith('As of ')), '')
    table = '\n'.join(rows)
    return f"""# {title}

[中文说明](README.md) · [Live site]({SITE}/en/official-price)

{lead}

| Plan | Cheapest country | Local price | USD / month | US price | Regions | Page |
| --- | --- | --- | --- | --- | --- | --- |
{table}

Data is refreshed daily by [GitHub Actions](.github/workflows/update.yml). AIPrice data, text and scripts are for noncommercial use only under [CC BY-NC 4.0](LICENSE). Credit AIPrice with a link to {SITE}/ and indicate changes when sharing. CSV and JSON files are in [data/](data/).

AIPrice only compares public prices and sells nothing. Subscribing from another country may require a local payment method, and each provider's terms apply.
"""


# ---------- README ----------

def badge(label: str, message: str, color: str, logo: str = '') -> str:
    q = lambda s: urllib.parse.quote(s.replace('-', '--').replace('_', '__'), safe='')
    url = f'https://img.shields.io/badge/{q(label)}-{q(message)}-{color}'
    if logo:
        url += f'?logo={logo}'
    return url


MCP_SECTION = """## 用 AI 查价（MCP）

[aiprice-mcp](https://github.com/{mcp_repo}) 是 AI价网的 MCP 服务，让 Claude Code、Cursor、Claude Desktop 等支持 MCP 的 AI 工具直接查 AI价网的实时价格。

Claude Code 一行添加：

```bash
claude mcp add aiprice -- npx -y github:{mcp_repo}
```

其他客户端在 MCP 配置里加：

```json
{{
  "mcpServers": {{
    "aiprice": {{ "command": "npx", "args": ["-y", "github:{mcp_repo}"] }}
  }}
}}
```

可以这样问：

- “现在卡网上 ChatGPT Plus 最便宜多少钱？”
- “Claude Pro 官方订阅哪个国家最便宜？比美区便宜多少？”
- “Gemini Pro 卡网最低价和官方最便宜地区差多少？”

不装 MCP 也可以：网站每个比价页都有给 AI 读的 Markdown 版（例如 [GPT Plus]({site}/md/market/category/gpt-plus.md)、[官方订阅价]({site}/md/official-price.md)），全站目录见 [llms.txt]({site}/llms.txt)。

"""

AI_MD_SECTION = """## 给 AI 读的价格数据

网站每个比价页都有给 AI 读的 Markdown 版（例如 [GPT Plus]({site}/md/market/category/gpt-plus.md)、[官方订阅价]({site}/md/official-price.md)），全站目录见 [llms.txt]({site}/llms.txt)。能联网的 AI 工具可以直接读取这些地址。

"""


def readme(d: dict, extra: dict) -> str:
    label, kind = d['label'], d['kind']
    note = '置顶商品优先，不保证是最低价。' if kind == 'reference' else ''
    archive = '旧版 [最低价历史](data/history/kawang-lowest.csv) 单独保留，不与参考价合并。' if kind == 'reference' else ''
    day = d['at'].strftime('%Y-%m-%d')
    stamp = d['at'].strftime('%Y-%m-%d %H:%M')
    shops, offers = d['shops'], d['offers']
    plans = len(d['official'])
    regions = extra['official'].get('regions')
    entries = extra['official'].get('entries')
    regions_text = f'{regions} 个国家和地区' if regions else '两百多个国家和地区'
    regions_en = f'{regions} countries and regions' if regions else 'more than 200 countries and regions'
    relays = extra['relays']
    relays_text = f'{relays} 家' if relays else '4000 多家'
    regions_in = f'在 {regions} 个国家和地区' if regions else '在两百多个国家和地区'
    relays_in = f'收录 {relays} 家' if relays else '收录 4000 多家'
    qq = extra['qq']

    gh = f'https://github.com/{REPO}'
    badges = [
        (f'{SITE}/', badge('网站', 'aiprice.club', '15803d'), 'AI价网'),
        (f'{gh}/actions/workflows/update.yml',
         f'https://img.shields.io/github/actions/workflow/status/{REPO}/update.yml?label={urllib.parse.quote("每日自动更新")}',
         '每日自动更新'),
        ('LICENSE', badge('数据和脚本', 'CC BY-NC 4.0', '2563eb'), '数据和脚本 CC BY-NC 4.0，仅限非商业使用'),
    ]
    if qq:
        badges.append((qq['url'], badge(qq['label'], qq['number'], '12b7f5', 'qq'), f'{qq["label"]} {qq["number"]}'))
    badges.append((f'{gh}/stargazers', f'https://img.shields.io/github/stars/{REPO}?style=social', 'GitHub Stars'))
    badge_html = '\n'.join(f'  <a href="{href}"><img src="{src}" alt="{alt}"></a>' for href, src, alt in badges)

    mcp = extra.get('mcp', False)
    ai_anchor = ('用 AI 查价', '#用-ai-查价mcp') if mcp else ('给 AI 读', '#给-ai-读的价格数据')
    nav = ' · '.join(f'<a href="{href}">{text}</a>' for text, href in [
        ('为什么用 AI价网', '#为什么用-ai价网'),
        (f'卡网{label}', f'#卡网{label}'),
        ('官方订阅价', '#官方订阅哪个地区最便宜'),
        ai_anchor,
        ('开放数据', '#开放数据'),
        ('TokenPrice', '#姊妹站-tokenprice'),
        ('English', 'README.en.md'),
    ])

    pages = extra['pages']
    doc = lambda kind, url, text: f'[{text}](docs/{kind}/{slug_of(url)}.md)' if slug_of(url) in pages[kind] else ''
    kawang_table = '\n'.join(
        f"| [{r['name']}]({r['url']}) | {r['price']} | {r['shops']} | {r['offers']} | {doc('kawang', r['url'], '价格说明')} |" for r in d['kawang'])
    official_table = '\n'.join(
        f"| [{r['name']}]({r['url']}) | {r['us']} | {r['cheapest']} | {r['regions']} | {doc('official', r['url'], '各国价格')} |" for r in d['official'])

    official_row = f'{plans} 个套餐，覆盖 {regions_text}'
    if entries:
        official_row += f'，官网和 App Store 共 {entries} 条'
    ai_section = (MCP_SECTION.format(site=SITE, mcp_repo=MCP_REPO) if mcp
                  else AI_MD_SECTION.format(site=SITE))
    ai_en = (f'For AI agents there is an MCP server, [aiprice-mcp](https://github.com/{MCP_REPO}), and every page has a Markdown version listed in [llms.txt]({SITE}/llms.txt).'
             if mcp else f'For AI agents, every page has a Markdown version listed in [llms.txt]({SITE}/llms.txt).')
    qq_line = f'，或加入 [{qq["label"]}：{qq["number"]}]({qq["url"]})' if qq else ''

    return f"""<div align="center">
  <a href="{SITE}/"><img src="assets/logo.svg" width="88" height="88" alt="AI价网"></a>
  <h1>AI价网 · 卡网比价与 AI 订阅价格数据</h1>
  <p>把 {shops} 家卡网店铺的 ChatGPT、Claude、Gemini、Grok 报价，和官方订阅{regions_in}的价格放在一起比。</p>
  <p>
{badge_html}
  </p>
  <p>{nav}</p>
</div>

<a href="{SITE}/"><img src="assets/screenshot-home.webp" alt="AI价网首页：商品报价、库存和店铺" width="100%"></a>

<sub>截图拍摄于 {SCREENSHOT_DATE}，页面上的数字以 [aiprice.club]({SITE}/) 实时显示为准。</sub>

[AI价网（aiprice.club）]({SITE}/)，英文名 AIPrice，也有人叫 AI价格网、AI比价网，是 AI 会员订阅比价网站：每小时采集卡网上 ChatGPT Plus/Pro、Claude Pro/Max、Gemini、Grok、Cursor 等账号与订阅的价格和库存，按标准商品归类后给出有货{label}；同时对比官方订阅在各国家和地区的官网价和 App Store 价。网站只比价、不卖货。

本仓库由 GitHub Actions 每天自动同步一次汇总数据。数据时间：{stamp}（北京时间）。

## 为什么用 AI价网

下面的数字由脚本在 {day} 从网站读取，每天自动刷新，都可以在网站上核实。

| 项目 | 数字 | 在哪核实 |
| --- | --- | --- |
| 卡网店铺 | {shops} 家（只算核验在线、有在售商品的店铺） | [首页]({SITE}/)标题下方 |
| 卡网报价 | {offers} 条 | [首页]({SITE}/)、[全部报价]({SITE}/market) |
| 官方订阅价 | {official_row} | [官方订阅价格对比]({SITE}/official-price) |
| 更新频率 | 卡网价格和库存每小时采集一轮；官方订阅价每 12 小时一次 | [数据说明]({SITE}/methodology) |
| API 中转站 | {relays_text}（姊妹站 TokenPrice） | [tokenprice.cc](https://tokenprice.cc/) |

- **同款归到一起**：报价按 GPT Plus、Claude Max 5x 等标准商品归类，方便比较不同店铺的报价。
- **看清买的是什么**：每条报价标出成品号、代充、卡密、车位，以及质保天数；日抛、短质保、功能受限等非标商品单独标出，不和标准商品一起比。
- **有货报价**：{note}筛选规则见[数据说明]({SITE}/methodology)。
- **只比价不卖货**：不参与交易，广告单独标注“赞助”或“官方合作”，最终价格以商家页面为准。
- 和其他 AI 比价站怎么选：网站上的[同类网站对比]({SITE}/guide/kawang-bijia-tools)按各站首页公开数字逐家列了收录规模和更新频率。

<details>
<summary>比价页截图：GPT Plus 各店铺报价</summary>

<a href="{SITE}/market/category/gpt-plus"><img src="assets/screenshot-gpt-plus.webp" alt="AI价网 GPT Plus 比价页：价格速览和渠道报价表" width="100%"></a>

</details>

## 卡网{label}

{day} 的有货{label}，共 {len(d['kawang'])} 个商品。{note}点商品名看全部店铺的报价、库存和交付方式。

| 商品 | {label} | 店铺数 | 有货报价 | 说明 |
| --- | --- | --- | --- | --- |
{kawang_table}

## 官方订阅哪个地区最便宜

{day} 的数据。官网直购价和 App Store 内购价，按当日汇率折算人民币。点套餐名看全部地区排名。

| 订阅 | 美区 | 最便宜地区 | 地区数 | 说明 |
| --- | --- | --- | --- | --- |
{official_table}

更多：[价格变动]({SITE}/price-changes) · [大模型 API 官方价格对比]({SITE}/llm-gateway/official-api-price) · [API 中转站价格榜]({SITE}/llm-gateway) · [AI 订阅术语表]({SITE}/glossary)

{ai_section}## 开放数据

`data/` 下的文件每天北京时间 9 点左右由 [GitHub Actions](.github/workflows/update.yml) 自动更新，可以直接用 raw 地址读取：

| 文件 | 内容 |
| --- | --- |
| [data/kawang-{kind}.csv](data/kawang-{kind}.csv) · [.json](data/kawang-{kind}.json) | 当天各商品卡网有货{label}、店铺数、有货报价数 |
| [data/official-price.csv](data/official-price.csv) · [.json](data/official-price.json) | 当天各官方订阅的美区价、最便宜地区和折合人民币 |
| [data/history/kawang-{kind}.csv](data/history/kawang-{kind}.csv) | 每天一份的卡网{label}历史。{archive} |
| [data/history/official-price.csv](data/history/official-price.csv) | 每天一份的官方订阅最低地区价历史 |

字段说明：

| 字段 | 含义 |
| --- | --- |
| `date` | 数据日期（北京时间） |
| `product` / `plan` | 标准商品名 / 官方订阅套餐名 |
| `url` | AI价网对应页面 |
| `{kind}_cny` | 卡网有货{label}，人民币。{note} |
| `shops` | 有该商品报价的店铺数 |
| `in_stock_offers` | 有货报价条数 |
| `us_price` | 美区价格（括号里是人民币折算） |
| `cheapest_region` | 最便宜的地区、渠道（官网或 App Store）和当地价格 |
| `cheapest_cny` | 最便宜地区折合人民币，取整 |
| `regions` | 该套餐有价格的国家和地区数 |

JSON 文件和同名 CSV 内容相同，外面多一层 `source`、`license`、`licenseUrl`、`updated_at`、`count`、`fields`，数字字段是数字类型：

```bash
curl -s https://raw.githubusercontent.com/{REPO}/main/data/kawang-{kind}.json
```

本仓库的自有数据、文字和脚本按 [CC BY-NC 4.0](LICENSE) 发布，**仅限非商业使用**。分享时请注明来源“AI价网”，附 {SITE}/ 和许可链接，并标明修改。商业比价、店铺定价、引流等商业用途须另行取得书面授权。网站源码不在本仓库。

## 同团队比价与开放数据矩阵

[AI价网（aiprice.club）]({SITE}/) 与以下站点由同一团队运营、共享底层每小时实时核验数据源，按不同查价场景专精分工：

| 站点名称 | 官方唯一域名 | 核心定位 | 开源数据仓库 |
| --- | --- | --- | --- |
| **AI价网 · AIPrice** | [aiprice.club](https://aiprice.club/) | AI 订阅与卡网比价总站（代充、成品号、车位与 244 区官方月费） | [AIprice-club/aiprice](https://github.com/{REPO}) |
| **卡网比价** | [kawangbijia.com](https://kawangbijia.com/) | 60+ 种 AI 订阅今日有货最低价、[每日涨跌榜](https://kawangbijia.com/price-changes)与历史走势周报 | [kawangbijia/ai-price-history](https://github.com/kawangbijia/ai-price-history) |
| **AI比价网** | [aibijia.club](https://aibijia.club/) | 按 AI 产品一页对照卡网、官方订阅、官方 API 与中转站四种买法成本 | [aibijia-club/ai-price-compare](https://github.com/aibijia-club/ai-price-compare) |
| **AI卡网** | [kawang.club](https://kawang.club/) | 2,200+ 家在线卡网店铺大全及 [16688](https://kawang.club/platform/16688)、[链动小铺](https://kawang.club/platform/ldxp)、[云猫寄售](https://kawang.club/platform/catfk) 平台核验 | [kawang-club/ai-kawang-list](https://github.com/kawang-club/ai-kawang-list) |
| **TokenPrice** | [tokenprice.cc](https://tokenprice.cc/) | {relays_in}在线 API 中转站实际倍率对比与 [Claude Code 专项榜](https://tokenprice.cc/relay/claude-code) | [{TOKENPRICE_REPO}](https://github.com/{TOKENPRICE_REPO}) |
| **APIPrice（API价格网）** | [apiprice.club](https://apiprice.club/) | 139 个大模型官方 API 定价、零付费 100 分参考分[中转站排行榜](https://apiprice.club/relay)与[真假/降智本地检测](https://apiprice.club/relay/check) | [apiprice-club/llm-api-prices](https://github.com/apiprice-club/llm-api-prices) |
| **APIPrice 票选** | [apiprice.cn](https://apiprice.cn/) | 3,800+ 家 API 中转站真实登录用户人气票选榜（0 付费置顶） | — |
| **OpenPrice** | [openprice.club](https://openprice.club/) | API 中转站倍率走势、可达率监测与开放 JSON 数据 | — |
| **PriceAI** | [priceai.club](https://priceai.club/) | AI 会员月费与 API 按量付费成本对照 | — |

## 常见问题

**卡网是什么？** 卡网（发卡网）是自动发货的虚拟商品网店，AI 卡网主要卖 ChatGPT、Claude、Gemini、Grok 的成品号、代充和 Team 车位。详见[卡网是什么、靠不靠谱]({SITE}/guide/what-is-kawang)。

**ChatGPT Plus 在卡网多少钱？** 见上表 GPT Plus 一行；成品号、代充、车位价格差别很大，[ChatGPT Plus 各种买法价格对比]({SITE}/guide/chatgpt-plus-price)里有详细说明。

**AI价网卖东西吗？** 不卖。AI价网只做比价和导航，不参与交易，最终价格以商家页面为准。

**价格不对、想收录店铺怎么办？** 在网站右上角点“收录”提交{qq_line}，也可以在本仓库开 Issue。

## Star 趋势

如果这些数据对你有用，请点个 Star，方便以后找到，也让更多人看到。

<a href="https://star-history.com/#{REPO}&Date"><img src="https://api.star-history.com/svg?repos={REPO.lower()}&type=Date" alt="Star 趋势" width="600"></a>

## English summary

[AIPrice (aiprice.club)]({SITE}/en) compares AI subscription prices for Chinese users. It tracks {shops} Chinese card shops (卡网) reselling ChatGPT, Claude, Gemini and Grok accounts and top-ups ({offers} offers, crawled hourly), and official subscription prices for {plans} plans in {regions_en} (official websites and the App Store, refreshed every 12 hours). This repository is updated daily by GitHub Actions with CSV and JSON snapshots: in-stock card-shop prices ({'reference prices, prioritizing pinned offers' if kind == 'reference' else 'lowest prices'}), and the cheapest country for each official plan. AIPrice data, text and scripts are for noncommercial use only under [CC BY-NC 4.0](LICENSE). {ai_en} AIPrice only compares prices and sells nothing; the seller's page is authoritative.
"""


def main() -> None:
    d = parse(fetch(SOURCE))
    extra = {
        'official': parse_official_scale(fetch_optional(OFFICIAL_MD)),
        'qq': parse_qq(fetch_optional(QQ_JSON)),
        'relays': parse_tokenprice(fetch_optional(TOKENPRICE_LLMS)),
        'mcp': mcp_published(),
    }
    day = d['at'].strftime('%Y-%m-%d')

    kind = d['kind']
    field = f'{kind}_cny'
    k_header = ['date', 'product', 'url', field, 'shops', 'in_stock_offers']
    k_rows = [[day, r['name'], r['url'], to_number(r['price']), r['shops'], r['offers']] for r in d['kawang']]
    write_csv(DATA / f'kawang-{kind}.csv', k_header, k_rows)
    write_json(DATA / f'kawang-{kind}.json', d['at'], k_header, k_rows, {field, 'shops', 'in_stock_offers'})
    append_history(DATA / 'history' / f'kawang-{kind}.csv', k_header, day, k_rows)

    o_header = ['date', 'plan', 'url', 'us_price', 'cheapest_region', 'cheapest_cny', 'regions']
    o_rows = [[day, r['name'], r['url'], r['us'], r['cheapest'], cny_from_cheapest(r['cheapest']), r['regions']]
              for r in d['official']]
    write_csv(DATA / 'official-price.csv', o_header, o_rows)
    write_json(DATA / 'official-price.json', d['at'], o_header, o_rows, {'cheapest_cny', 'regions'})
    append_history(DATA / 'history' / 'official-price.csv', o_header, day, o_rows)

    extra['pages'] = write_pages(d)
    english = readme_en(d, extra['pages'])
    if english:
        (ROOT / 'README.en.md').write_text(english, encoding='utf-8')
    (ROOT / 'README.md').write_text(readme(d, extra), encoding='utf-8')
    print(f"{day}: 卡网 {len(k_rows)} 行，官方 {len(o_rows)} 行；"
          f"官方价地区 {extra['official'].get('regions', '—')}、条数 {extra['official'].get('entries', '—')}；"
          f"QQ 群 {extra['qq']['number'] if extra['qq'] else '—'}；TokenPrice 中转站 {extra['relays'] or '—'}；"
          f"MCP 一节 {'显示' if extra['mcp'] else '未显示（aiprice-mcp 未公开或无 bin）'}；"
          f"分页 卡网 {len(extra['pages']['kawang'])}、官方 {len(extra['pages']['official'])}、英文 {len(extra['pages']['en'])}",
          file=sys.stderr)


if __name__ == '__main__':
    main()
