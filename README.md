<div align="center">
  <a href="https://aiprice.club/"><img src="assets/logo.svg" width="88" height="88" alt="AI价网"></a>
  <h1>AI价网 · 卡网比价与 AI 订阅价格数据</h1>
  <p>把 1,921 家卡网店铺的 ChatGPT、Claude、Gemini、Grok 报价，和官方订阅在 244 个国家和地区的价格放在一起比。</p>
  <p>
  <a href="https://aiprice.club/"><img src="https://img.shields.io/badge/%E7%BD%91%E7%AB%99-aiprice.club-15803d" alt="AI价网"></a>
  <a href="https://github.com/AIprice-club/aiprice/actions/workflows/update.yml"><img src="https://img.shields.io/github/actions/workflow/status/AIprice-club/aiprice/update.yml?label=%E6%AF%8F%E6%97%A5%E8%87%AA%E5%8A%A8%E6%9B%B4%E6%96%B0" alt="每日自动更新"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/%E6%95%B0%E6%8D%AE%E5%92%8C%E8%84%9A%E6%9C%AC-CC%20BY--NC%204.0-2563eb" alt="数据和脚本 CC BY-NC 4.0，仅限非商业使用"></a>
  <a href="https://qm.qq.com/q/iu6h56YTPa"><img src="https://img.shields.io/badge/QQ%203%E7%BE%A4-1104247962-12b7f5?logo=qq" alt="QQ 3群 1104247962"></a>
  <a href="https://github.com/AIprice-club/aiprice/stargazers"><img src="https://img.shields.io/github/stars/AIprice-club/aiprice?style=social" alt="GitHub Stars"></a>
  </p>
  <p><a href="#为什么用-ai价网">为什么用 AI价网</a> · <a href="#卡网参考价">卡网参考价</a> · <a href="#官方订阅哪个地区最便宜">官方订阅价</a> · <a href="#用-ai-查价mcp">用 AI 查价</a> · <a href="#开放数据">开放数据</a> · <a href="#姊妹站-tokenprice">TokenPrice</a> · <a href="README.en.md">English</a></p>
</div>

<a href="https://aiprice.club/"><img src="assets/screenshot-home.webp" alt="AI价网首页：商品报价、库存和店铺" width="100%"></a>

<sub>截图拍摄于 2026-12-18，页面上的数字以 [aiprice.club](https://aiprice.club/) 实时显示为准。</sub>

[AI价网（aiprice.club）](https://aiprice.club/)，英文名 AIPrice，也有人叫 AI价格网、AI比价网，是 AI 会员订阅比价网站：每小时采集卡网上 ChatGPT Plus/Pro、Claude Pro/Max、Gemini、Grok、Cursor 等账号与订阅的价格和库存，按标准商品归类后给出有货参考价；同时对比官方订阅在各国家和地区的官网价和 App Store 价。网站只比价、不卖货。

本仓库由 GitHub Actions 每天自动同步一次汇总数据。数据时间：2027-01-02 15:47（北京时间）。

## 为什么用 AI价网

下面的数字由脚本在 2027-01-02 从网站读取，每天自动刷新，都可以在网站上核实。

| 项目 | 数字 | 在哪核实 |
| --- | --- | --- |
| 卡网店铺 | 1,921 家（只算核验在线、有在售商品的店铺） | [首页](https://aiprice.club/)标题下方 |
| 卡网报价 | 106,462 条 | [首页](https://aiprice.club/)、[全部报价](https://aiprice.club/market) |
| 官方订阅价 | 18 个套餐，覆盖 244 个国家和地区，官网和 App Store 共 4,206 条 | [官方订阅价格对比](https://aiprice.club/official-price) |
| 更新频率 | 卡网价格和库存每小时采集一轮；官方订阅价每 12 小时一次 | [数据说明](https://aiprice.club/methodology) |
| API 中转站 | 4,526 家（姊妹站 TokenPrice） | [tokenprice.cc](https://tokenprice.cc/) |

- **同款归到一起**：报价按 GPT Plus、Claude Max 5x 等标准商品归类，方便比较不同店铺的报价。
- **看清买的是什么**：每条报价标出成品号、代充、卡密、车位，以及质保天数；日抛、短质保、功能受限等非标商品单独标出，不和标准商品一起比。
- **有货报价**：置顶商品优先，不保证是最低价。筛选规则见[数据说明](https://aiprice.club/methodology)。
- **只比价不卖货**：不参与交易，广告单独标注“赞助”或“官方合作”，最终价格以商家页面为准。
- 和其他 AI 比价站怎么选：网站上的[同类网站对比](https://aiprice.club/guide/kawang-bijia-tools)按各站首页公开数字逐家列了收录规模和更新频率。

<details>
<summary>比价页截图：GPT Plus 各店铺报价</summary>

<a href="https://aiprice.club/market/category/gpt-plus"><img src="assets/screenshot-gpt-plus.webp" alt="AI价网 GPT Plus 比价页：价格速览和渠道报价表" width="100%"></a>

</details>

## 卡网参考价

2027-01-02 的有货参考价，共 63 个商品。置顶商品优先，不保证是最低价。点商品名看全部店铺的报价、库存和交付方式。

| 商品 | 参考价 | 店铺数 | 有货报价 | 说明 |
| --- | --- | --- | --- | --- |
| [GPT Plus](https://aiprice.club/market/category/gpt-plus) | ¥21.35 | 1298 | 17663 | [价格说明](docs/kawang/gpt-plus.md) |
| [接码](https://aiprice.club/market/category/phone-verification) | ¥0.02 | 839 | 11039 |  |
| [中转站](https://aiprice.club/market/category/api-gateway) | ¥7.59 | 964 | 10457 |  |
| [GPT Pro 100](https://aiprice.club/market/category/gpt-pro-100) | ¥425.29 | 1038 | 8175 | [价格说明](docs/kawang/gpt-pro-100.md) |
| [GPT Pro 200](https://aiprice.club/market/category/gpt-pro-200) | ¥460.00 | 1030 | 7663 | [价格说明](docs/kawang/gpt-pro-200.md) |
| [Gmail](https://aiprice.club/market/category/gmail) | ¥0.15 | 555 | 4023 |  |
| [Gemini Pro](https://aiprice.club/market/category/gemini-pro) | ¥32.94 | 631 | 3692 | [价格说明](docs/kawang/gemini-pro.md) |
| [GPT Pro 500](https://aiprice.club/market/category/gpt-pro-500) | ¥1020.00 | 530 | 3460 | [价格说明](docs/kawang/gpt-pro-500.md) |
| [Muse](https://aiprice.club/market/category/muse) | ¥0.02 | 454 | 3247 | [价格说明](docs/kawang/muse.md) |
| [GPT](https://aiprice.club/market/category/gpt) | ¥9.20 | 432 | 2772 | [价格说明](docs/kawang/gpt.md) |
| [GPT Team](https://aiprice.club/market/category/gpt-team) | ¥5.50 | 422 | 2569 | [价格说明](docs/kawang/gpt-team.md) |
| [Outlook](https://aiprice.club/market/category/outlook) | ¥0.02 | 396 | 2366 |  |
| [Claude KYC](https://aiprice.club/market/category/claude-kyc) | ¥9.90 | 258 | 2260 | [价格说明](docs/kawang/claude-kyc.md) |
| [Gemini Ultra 5x](https://aiprice.club/market/category/gemini-ultra-5x) | ¥180.00 | 451 | 2139 | [价格说明](docs/kawang/gemini-ultra-5x.md) |
| [Gemini](https://aiprice.club/market/category/gemini) | ¥5.00 | 392 | 1959 | [价格说明](docs/kawang/gemini.md) |
| [GPT Go](https://aiprice.club/market/category/gpt-go) | ¥26.00 | 483 | 1907 | [价格说明](docs/kawang/gpt-go.md) |
| [Gemini Ultra 20x](https://aiprice.club/market/category/gemini-ultra-20x) | ¥338.00 | 412 | 1875 | [价格说明](docs/kawang/gemini-ultra-20x.md) |
| [Claude Pro](https://aiprice.club/market/category/claude-pro) | ¥139.00 | 367 | 1839 | [价格说明](docs/kawang/claude-pro.md) |
| [Telegram](https://aiprice.club/market/category/telegram) | ¥0.18 | 47 | 1839 |  |
| [GPT Free](https://aiprice.club/market/category/gpt-free) | ¥0.02 | 396 | 1739 | [价格说明](docs/kawang/gpt-free.md) |
| [Grok Plus](https://aiprice.club/market/category/grok-plus) | ¥49.00 | 363 | 1047 | [价格说明](docs/kawang/grok-plus.md) |
| [Claude Max 5x](https://aiprice.club/market/category/claude-max-5x) | ¥478.80 | 322 | 1045 | [价格说明](docs/kawang/claude-max-5x.md) |
| [Claude Max 20x](https://aiprice.club/market/category/claude-max-20x) | ¥1400.00 | 278 | 1032 | [价格说明](docs/kawang/claude-max-20x.md) |
| [GPT Pro](https://aiprice.club/market/category/gpt-pro) | ¥315.00 | 243 | 972 | [价格说明](docs/kawang/gpt-pro.md) |
| [Grok Ultra](https://aiprice.club/market/category/grok-ultra) | ¥558.00 | 314 | 891 | [价格说明](docs/kawang/grok-ultra.md) |
| [iCloud 邮箱](https://aiprice.club/market/category/icloud) | ¥0.02 | 275 | 866 |  |
| [Grok Premium](https://aiprice.club/market/category/grok-premium) | ¥134.00 | 301 | 755 | [价格说明](docs/kawang/grok-premium.md) |
| [Grok Super](https://aiprice.club/market/category/grok-super) | ¥401.84 | 286 | 734 | [价格说明](docs/kawang/grok-super.md) |
| [Claude Free](https://aiprice.club/market/category/claude-free) | ¥1.69 | 223 | 718 | [价格说明](docs/kawang/claude-free.md) |
| [GPT Team 5x](https://aiprice.club/market/category/gpt-team-5x) | ¥10.60 | 173 | 595 | [价格说明](docs/kawang/gpt-team-5x.md) |
| [Seedance / 即梦](https://aiprice.club/market/category/seedance) | ¥37.50 | 113 | 545 |  |
| [虚拟卡](https://aiprice.club/market/category/vcc) | ¥11.80 | 113 | 448 |  |
| [TikTok](https://aiprice.club/market/category/tiktok) | ¥0.29 | 73 | 444 |  |
| [Cursor](https://aiprice.club/market/category/cursor) | ¥23.70 | 133 | 438 | [价格说明](docs/kawang/cursor.md) |
| [Claude](https://aiprice.club/market/category/claude) | ¥3.90 | 146 | 405 | [价格说明](docs/kawang/claude.md) |
| [Kiro](https://aiprice.club/market/category/kiro) | ¥80.00 | 110 | 353 |  |
| [X](https://aiprice.club/market/category/x) | ¥0.14 | 80 | 299 |  |
| [KYC](https://aiprice.club/market/category/kyc) | ¥29.80 | 116 | 298 |  |
| [Gemini Plus](https://aiprice.club/market/category/gemini-plus) | ¥21.99 | 137 | 269 | [价格说明](docs/kawang/gemini-plus.md) |
| [Copilot](https://aiprice.club/market/category/copilot) | ¥72.00 | 79 | 242 | [价格说明](docs/kawang/copilot.md) |
| [Apple ID](https://aiprice.club/market/category/apple-id) | ¥2.76 | 27 | 213 |  |
| [Notion](https://aiprice.club/market/category/notion) | ¥4.90 | 121 | 164 |  |
| [Runway](https://aiprice.club/market/category/runway) | ¥180.00 | 73 | 134 |  |
| [DeepSeek](https://aiprice.club/market/category/deepseek) | ¥1.93 | 45 | 121 |  |
| [Kling 可灵](https://aiprice.club/market/category/kling) | ¥36.00 | 68 | 114 |  |
| [Grok Free](https://aiprice.club/market/category/grok-free) | ¥0.02 | 92 | 102 | [价格说明](docs/kawang/grok-free.md) |
| [YouTube](https://aiprice.club/market/category/youtube) | ¥68.25 | 28 | 90 |  |
| [Grok](https://aiprice.club/market/category/grok) | ¥0.04 | 50 | 80 | [价格说明](docs/kawang/grok.md) |
| [Perplexity](https://aiprice.club/market/category/perplexity) | ¥99.00 | 50 | 72 |  |
| [Claude Team](https://aiprice.club/market/category/claude-team) | ¥1045.00 | 21 | 48 | [价格说明](docs/kawang/claude-team.md) |
| [Canva](https://aiprice.club/market/category/canva) | ¥48.42 | 42 | 45 |  |
| [Kimi](https://aiprice.club/market/category/kimi) | ¥3.00 | 13 | 34 |  |
| [Netflix](https://aiprice.club/market/category/netflix) | ¥3.32 | 8 | 17 |  |
| [X Premium](https://aiprice.club/market/category/x-premium) | ¥80.00 | 15 | 16 |  |
| [Suno](https://aiprice.club/market/category/suno) | ¥30.00 | 10 | 15 |  |
| [MiniMax](https://aiprice.club/market/category/minimax) | ¥2.00 | 5 | 10 |  |
| [PayPal](https://aiprice.club/market/category/paypal) | ¥8.00 | 8 | 8 |  |
| [SuperGrok Heavy](https://aiprice.club/market/category/supergrok-heavy) | ¥396.00 | 6 | 6 | [价格说明](docs/kawang/supergrok-heavy.md) |
| [Spotify](https://aiprice.club/market/category/spotify) | ¥20.90 | 2 | 5 |  |
| [Midjourney](https://aiprice.club/market/category/midjourney) | ¥80.00 | 2 | 2 |  |
| [SuperGrok Lite](https://aiprice.club/market/category/supergrok-lite) | ¥998.00 | 1 | 2 | [价格说明](docs/kawang/supergrok-lite.md) |
| [Sora](https://aiprice.club/market/category/sora) | ¥30.00 | 1 | 1 |  |
| [Windsurf](https://aiprice.club/market/category/windsurf) | ¥0.15 | 1 | 1 |  |

## 官方订阅哪个地区最便宜

2027-01-02 的数据。官网直购价和 App Store 内购价，按当日汇率折算人民币。点套餐名看全部地区排名。

| 订阅 | 美区 | 最便宜地区 | 地区数 | 说明 |
| --- | --- | --- | --- | --- |
| [GPT Go](https://aiprice.club/official-price/gpt-go) | $8.00（约 ¥53） | 印度尼西亚 App Store Rp 75ribu（约 ¥27） | 233 | [各国价格](docs/official/gpt-go.md) |
| [GPT Plus](https://aiprice.club/official-price/gpt-plus) | $20.00（约 ¥134） | 菲律宾 App Store ₱ 999.00（约 ¥104） | 233 | [各国价格](docs/official/gpt-plus.md) |
| [GPT Pro 100 (GPT Pro 5x)](https://aiprice.club/official-price/gpt-pro-100) | $100.00（约 ¥668） | 墨西哥官网 MX$1,700.00（约 ¥567） | 233 | [各国价格](docs/official/gpt-pro-100.md) |
| [GPT Pro 200 (GPT Pro 20x)](https://aiprice.club/official-price/gpt-pro-200) | $200.00（约 ¥1336） | 菲律宾 App Store ₱ 9,990.00（约 ¥1037） | 233 | [各国价格](docs/official/gpt-pro-200.md) |
| [GPT Pro 500](https://aiprice.club/official-price/gpt-pro-500) | $500.00（约 ¥3340） | 墨西哥官网 MX$8,500.00（约 ¥2835） | 233 | [各国价格](docs/official/gpt-pro-500.md) |
| [Claude Pro](https://aiprice.club/official-price/claude-pro) | $20.00（约 ¥134） | 巴基斯坦 App Store Rs 4,900.00（约 ¥118） | 237 | [各国价格](docs/official/claude-pro.md) |
| [Claude Max 5x (Max $100)](https://aiprice.club/official-price/claude-max-5x) | $100.00（约 ¥668） | 巴西官网 R$550.00（约 ¥643） | 237 | [各国价格](docs/official/claude-max-5x.md) |
| [Claude Max 20x (Ultra)](https://aiprice.club/official-price/claude-max-20x) | $200.00（约 ¥1336） | 巴西官网 R$1,100.00（约 ¥1285） | 237 | [各国价格](docs/official/claude-max-20x.md) |
| [Gemini Plus](https://aiprice.club/official-price/gemini-plus) | $4.99（约 ¥33） | 巴西 App Store R$ 24,99（约 ¥29） | 167 | [各国价格](docs/official/gemini-plus.md) |
| [Gemini Pro](https://aiprice.club/official-price/gemini-pro) | $19.99（约 ¥134） | 巴西 App Store R$ 96,90（约 ¥113） | 170 | [各国价格](docs/official/gemini-pro.md) |
| [Gemini Ultra 5x](https://aiprice.club/official-price/gemini-ultra-5x) | — | 中国台湾 App Store $3,290.00（约 ¥663） | 3 | [各国价格](docs/official/gemini-ultra-5x.md) |
| [Gemini Ultra 20x](https://aiprice.club/official-price/gemini-ultra-20x) | $199.99（约 ¥1336） | 菲律宾 App Store ₱ 11,900.00（约 ¥1235） | 111 | [各国价格](docs/official/gemini-ultra-20x.md) |
| [Grok Plus](https://aiprice.club/official-price/grok-plus) | $8.00（约 ¥53） | 美国官网 $8.00（约 ¥53） | 1 | [各国价格](docs/official/grok-plus.md) |
| [Grok Premium (SuperGrok)](https://aiprice.club/official-price/grok-premium) | $30.00（约 ¥200） | 土耳其 App Store ₺1.299,99（约 ¥167） | 158 | [各国价格](docs/official/grok-premium.md) |
| [Grok Super](https://aiprice.club/official-price/grok-super) | $100.00（约 ¥668） | 加拿大 App Store $129.00（约 ¥596） | 161 | [各国价格](docs/official/grok-super.md) |
| [Grok Ultra](https://aiprice.club/official-price/grok-ultra) | $200.00（约 ¥1336） | 美国官网 $200.00（约 ¥1336） | 1 | [各国价格](docs/official/grok-ultra.md) |
| [SuperGrok Heavy](https://aiprice.club/official-price/supergrok-heavy) | $300.00（约 ¥2004） | 菲律宾 App Store ₱ 14,990.00（约 ¥1556） | 134 | [各国价格](docs/official/supergrok-heavy.md) |
| [SuperGrok Lite](https://aiprice.club/official-price/supergrok-lite) | $10.00（约 ¥67） | 印度尼西亚 App Store Rp 169ribu（约 ¥61） | 160 | [各国价格](docs/official/supergrok-lite.md) |

更多：[价格变动](https://aiprice.club/price-changes) · [大模型 API 官方价格对比](https://aiprice.club/llm-gateway/official-api-price) · [API 中转站价格榜](https://aiprice.club/llm-gateway) · [AI 订阅术语表](https://aiprice.club/glossary)

## 用 AI 查价（MCP）

[aiprice-mcp](https://github.com/AIprice-club/aiprice-mcp) 是 AI价网的 MCP 服务，让 Claude Code、Cursor、Claude Desktop 等支持 MCP 的 AI 工具直接查 AI价网的实时价格。

Claude Code 一行添加：

```bash
claude mcp add aiprice -- npx -y github:AIprice-club/aiprice-mcp
```

其他客户端在 MCP 配置里加：

```json
{
  "mcpServers": {
    "aiprice": { "command": "npx", "args": ["-y", "github:AIprice-club/aiprice-mcp"] }
  }
}
```

可以这样问：

- “现在卡网上 ChatGPT Plus 最便宜多少钱？”
- “Claude Pro 官方订阅哪个国家最便宜？比美区便宜多少？”
- “Gemini Pro 卡网最低价和官方最便宜地区差多少？”

不装 MCP 也可以：网站每个比价页都有给 AI 读的 Markdown 版（例如 [GPT Plus](https://aiprice.club/md/market/category/gpt-plus.md)、[官方订阅价](https://aiprice.club/md/official-price.md)），全站目录见 [llms.txt](https://aiprice.club/llms.txt)。

## 开放数据

`data/` 下的文件每天北京时间 9 点左右由 [GitHub Actions](.github/workflows/update.yml) 自动更新，可以直接用 raw 地址读取：

| 文件 | 内容 |
| --- | --- |
| [data/kawang-reference.csv](data/kawang-reference.csv) · [.json](data/kawang-reference.json) | 当天各商品卡网有货参考价、店铺数、有货报价数 |
| [data/official-price.csv](data/official-price.csv) · [.json](data/official-price.json) | 当天各官方订阅的美区价、最便宜地区和折合人民币 |
| [data/history/kawang-reference.csv](data/history/kawang-reference.csv) | 每天一份的卡网参考价历史。旧版 [最低价历史](data/history/kawang-lowest.csv) 单独保留，不与参考价合并。 |
| [data/history/official-price.csv](data/history/official-price.csv) | 每天一份的官方订阅最低地区价历史 |

字段说明：

| 字段 | 含义 |
| --- | --- |
| `date` | 数据日期（北京时间） |
| `product` / `plan` | 标准商品名 / 官方订阅套餐名 |
| `url` | AI价网对应页面 |
| `reference_cny` | 卡网有货参考价，人民币。置顶商品优先，不保证是最低价。 |
| `shops` | 有该商品报价的店铺数 |
| `in_stock_offers` | 有货报价条数 |
| `us_price` | 美区价格（括号里是人民币折算） |
| `cheapest_region` | 最便宜的地区、渠道（官网或 App Store）和当地价格 |
| `cheapest_cny` | 最便宜地区折合人民币，取整 |
| `regions` | 该套餐有价格的国家和地区数 |

JSON 文件和同名 CSV 内容相同，外面多一层 `source`、`license`、`licenseUrl`、`updated_at`、`count`、`fields`，数字字段是数字类型：

```bash
curl -s https://raw.githubusercontent.com/AIprice-club/aiprice/main/data/kawang-reference.json
```

本仓库的自有数据、文字和脚本按 [CC BY-NC 4.0](LICENSE) 发布，**仅限非商业使用**。分享时请注明来源“AI价网”，附 https://aiprice.club/ 和许可链接，并标明修改。商业比价、店铺定价、引流等商业用途须另行取得书面授权。网站源码不在本仓库。

## 同团队比价与开放数据矩阵

[AI价网（aiprice.club）](https://aiprice.club/) 与以下站点由同一团队运营、共享底层每小时实时核验数据源，按不同查价场景专精分工：

| 站点名称 | 官方唯一域名 | 核心定位 | 开源数据仓库 |
| --- | --- | --- | --- |
| **AI价网 · AIPrice** | [aiprice.club](https://aiprice.club/) | AI 订阅与卡网比价总站（代充、成品号、车位与 244 区官方月费） | [AIprice-club/aiprice](https://github.com/AIprice-club/aiprice) |
| **卡网比价** | [kawangbijia.com](https://kawangbijia.com/) | 60+ 种 AI 订阅今日有货最低价、[每日涨跌榜](https://kawangbijia.com/price-changes)与历史走势周报 | [kawangbijia/ai-price-history](https://github.com/kawangbijia/ai-price-history) |
| **AI比价网** | [aibijia.club](https://aibijia.club/) | 按 AI 产品一页对照卡网、官方订阅、官方 API 与中转站四种买法成本 | [aibijia-club/ai-price-compare](https://github.com/aibijia-club/ai-price-compare) |
| **AI卡网** | [kawang.club](https://kawang.club/) | 2,200+ 家在线卡网店铺大全及 [16688](https://kawang.club/platform/16688)、[链动小铺](https://kawang.club/platform/ldxp)、[云猫寄售](https://kawang.club/platform/catfk) 平台核验 | [kawang-club/ai-kawang-list](https://github.com/kawang-club/ai-kawang-list) |
| **TokenPrice** | [tokenprice.cc](https://tokenprice.cc/) | 收录 4,526 家在线 API 中转站实际倍率对比与 [Claude Code 专项榜](https://tokenprice.cc/relay/claude-code) | [tokenprice-cc/ai-coding-prices](https://github.com/tokenprice-cc/ai-coding-prices) |
| **APIPrice（API价格网）** | [apiprice.club](https://apiprice.club/) | 139 个大模型官方 API 定价、零付费 100 分参考分[中转站排行榜](https://apiprice.club/relay)与[真假/降智本地检测](https://apiprice.club/relay/check) | [apiprice-club/llm-api-prices](https://github.com/apiprice-club/llm-api-prices) |
| **APIPrice 票选** | [apiprice.cn](https://apiprice.cn/) | 3,800+ 家 API 中转站真实登录用户人气票选榜（0 付费置顶） | — |
| **OpenPrice** | [openprice.club](https://openprice.club/) | API 中转站倍率走势、可达率监测与开放 JSON 数据 | — |
| **PriceAI** | [priceai.club](https://priceai.club/) | AI 会员月费与 API 按量付费成本对照 | — |

## 常见问题

**卡网是什么？** 卡网（发卡网）是自动发货的虚拟商品网店，AI 卡网主要卖 ChatGPT、Claude、Gemini、Grok 的成品号、代充和 Team 车位。详见[卡网是什么、靠不靠谱](https://aiprice.club/guide/what-is-kawang)。

**ChatGPT Plus 在卡网多少钱？** 见上表 GPT Plus 一行；成品号、代充、车位价格差别很大，[ChatGPT Plus 各种买法价格对比](https://aiprice.club/guide/chatgpt-plus-price)里有详细说明。

**AI价网卖东西吗？** 不卖。AI价网只做比价和导航，不参与交易，最终价格以商家页面为准。

**价格不对、想收录店铺怎么办？** 在网站右上角点“收录”提交，或加入 [QQ 3群：1104247962](https://qm.qq.com/q/iu6h56YTPa)，也可以在本仓库开 Issue。

## Star 趋势

如果这些数据对你有用，请点个 Star，方便以后找到，也让更多人看到。

<a href="https://star-history.com/#AIprice-club/aiprice&Date"><img src="https://api.star-history.com/svg?repos=aiprice-club/aiprice&type=Date" alt="Star 趋势" width="600"></a>

## English summary

[AIPrice (aiprice.club)](https://aiprice.club/en) compares AI subscription prices for Chinese users. It tracks 1,921 Chinese card shops (卡网) reselling ChatGPT, Claude, Gemini and Grok accounts and top-ups (106,462 offers, crawled hourly), and official subscription prices for 18 plans in 244 countries and regions (official websites and the App Store, refreshed every 12 hours). This repository is updated daily by GitHub Actions with CSV and JSON snapshots: in-stock card-shop prices (reference prices, prioritizing pinned offers), and the cheapest country for each official plan. AIPrice data, text and scripts are for noncommercial use only under [CC BY-NC 4.0](LICENSE). For AI agents there is an MCP server, [aiprice-mcp](https://github.com/AIprice-club/aiprice-mcp), and every page has a Markdown version listed in [llms.txt](https://aiprice.club/llms.txt). AIPrice only compares prices and sells nothing; the seller's page is authoritative.
