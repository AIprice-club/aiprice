<div align="center">
  <a href="https://aiprice.club/"><img src="assets/logo.svg" width="88" height="88" alt="AI价网"></a>
  <h1>AI价网 · 卡网比价与 AI 订阅价格数据</h1>
  <p>把 2,009 家卡网店铺的 ChatGPT、Claude、Gemini、Grok 报价，和官方订阅在 244 个国家和地区的价格放在一起比。</p>
  <p>
  <a href="https://aiprice.club/"><img src="https://img.shields.io/badge/%E7%BD%91%E7%AB%99-aiprice.club-15803d" alt="AI价网"></a>
  <a href="https://github.com/AIprice-club/aiprice/actions/workflows/update.yml"><img src="https://img.shields.io/github/actions/workflow/status/AIprice-club/aiprice/update.yml?label=%E6%AF%8F%E6%97%A5%E8%87%AA%E5%8A%A8%E6%9B%B4%E6%96%B0" alt="每日自动更新"></a>
  <a href="#开放数据"><img src="https://img.shields.io/badge/%E6%95%B0%E6%8D%AE%E8%AE%B8%E5%8F%AF-CC%20BY%204.0-2563eb" alt="数据许可 CC BY 4.0"></a>
  <a href="scripts/LICENSE"><img src="https://img.shields.io/badge/%E8%84%9A%E6%9C%AC-MIT-64748b" alt="脚本许可 MIT"></a>
  <a href="https://qm.qq.com/q/8iSAYJpjLG"><img src="https://img.shields.io/badge/QQ%20%E7%BE%A4-1098552535-12b7f5?logo=qq" alt="QQ 群 1098552535"></a>
  <a href="https://github.com/AIprice-club/aiprice/stargazers"><img src="https://img.shields.io/github/stars/AIprice-club/aiprice?style=social" alt="GitHub Stars"></a>
  </p>
  <p><a href="#为什么用-ai价网">为什么用 AI价网</a> · <a href="#卡网最低价">卡网最低价</a> · <a href="#官方订阅哪个地区最便宜">官方订阅价</a> · <a href="#用-ai-查价mcp">用 AI 查价</a> · <a href="#开放数据">开放数据</a> · <a href="#姊妹站-tokenprice">TokenPrice</a> · <a href="README.en.md">English</a></p>
</div>

<a href="https://aiprice.club/"><img src="assets/screenshot-home.webp" alt="AI价网首页：各标准商品的卡网有货最低价、库存和最低价店铺" width="100%"></a>

<sub>截图拍摄于 2026-12-01，页面上的数字以 [aiprice.club](https://aiprice.club/) 实时显示为准。</sub>

[AI价网（aiprice.club）](https://aiprice.club/)，英文名 AIPrice，也有人叫 AI价格网、AI比价网，是 AI 会员订阅比价网站：每小时采集卡网上 ChatGPT Plus/Pro、Claude Pro/Max、Gemini、Grok、Cursor 等账号与订阅的价格和库存，按标准商品归类后给出有货最低价；同时对比官方订阅在各国家和地区的官网价和 App Store 价。网站只比价、不卖货。

本仓库由 GitHub Actions 每天自动同步一次汇总数据。数据时间：2026-12-16 04:13（北京时间）。

## 为什么用 AI价网

下面的数字由脚本在 2026-12-16 从网站读取，每天自动刷新，都可以在网站上核实。

| 项目 | 数字 | 在哪核实 |
| --- | --- | --- |
| 卡网店铺 | 2,009 家（只算核验在线、有在售商品的店铺） | [首页](https://aiprice.club/)标题下方 |
| 卡网报价 | 83,245 条 | [首页](https://aiprice.club/)、[全部报价](https://aiprice.club/market) |
| 官方订阅价 | 18 个套餐，覆盖 244 个国家和地区，官网和 App Store 共 4,236 条 | [官方订阅价格对比](https://aiprice.club/official-price) |
| 更新频率 | 卡网价格和库存每小时采集一轮；官方订阅价每 12 小时一次 | [数据说明](https://aiprice.club/methodology) |
| API 中转站 | 3,974 家（姊妹站 TokenPrice） | [tokenprice.cc](https://tokenprice.cc/) |

- **同款归到一起**：报价按 GPT Plus、Claude Max 5x 等标准商品归类，直接看到全网有货最低价和最低价店铺。
- **看清买的是什么**：每条报价标出成品号、代充、卡密、车位，以及质保天数；日抛、短质保、功能受限等非标商品单独标出，不和标准商品一起比。
- **最低价只算真实有货**：缺货、打烊、下线的店铺自动剔除，引流价和异常低价不进最低价，规则写在[数据说明](https://aiprice.club/methodology)。
- **只比价不卖货**：不参与交易，广告单独标注“赞助”或“官方合作”，最终价格以商家页面为准。
- 和其他 AI 比价站怎么选：网站上的[同类网站对比](https://aiprice.club/guide/kawang-bijia-tools)按各站首页公开数字逐家列了收录规模和更新频率。

<details>
<summary>比价页截图：GPT Plus 各店铺报价</summary>

<a href="https://aiprice.club/market/category/gpt-plus"><img src="assets/screenshot-gpt-plus.webp" alt="AI价网 GPT Plus 比价页：价格速览和渠道报价表" width="100%"></a>

</details>

## 卡网最低价

2026-12-16 的有货最低价，共 43 个商品。点商品名看全部店铺的报价、库存和交付方式。

| 商品 | 最低价 | 店铺数 | 有货报价 | 说明 |
| --- | --- | --- | --- | --- |
| [GPT Plus](https://aiprice.club/market/category/gpt-plus) | ¥11.50 | 1360 | 12097 | [价格说明](docs/kawang/gpt-plus.md) |
| [接码](https://aiprice.club/market/category/phone-verification) | ¥0.02 | 863 | 5652 |  |
| [中转站](https://aiprice.club/market/category/api-gateway) | ¥7.99 | 995 | 6514 |  |
| [GPT Pro 100](https://aiprice.club/market/category/gpt-pro-100) | ¥401.50 | 1000 | 4603 | [价格说明](docs/kawang/gpt-pro-100.md) |
| [GPT Pro 200](https://aiprice.club/market/category/gpt-pro-200) | ¥500.00 | 966 | 4415 | [价格说明](docs/kawang/gpt-pro-200.md) |
| [Gmail](https://aiprice.club/market/category/gmail) | ¥0.03 | 642 | 2995 |  |
| [Gemini Pro](https://aiprice.club/market/category/gemini-pro) | ¥17.00 | 706 | 2376 | [价格说明](docs/kawang/gemini-pro.md) |
| [GPT Team](https://aiprice.club/market/category/gpt-team) | ¥6.60 | 535 | 2136 | [价格说明](docs/kawang/gpt-team.md) |
| [Muse](https://aiprice.club/market/category/muse) | ¥0.02 | 441 | 2241 | [价格说明](docs/kawang/muse.md) |
| [Outlook](https://aiprice.club/market/category/outlook) | ¥0.02 | 420 | 1636 |  |
| [GPT](https://aiprice.club/market/category/gpt) | ¥9.00 | 417 | 1869 | [价格说明](docs/kawang/gpt.md) |
| [GPT Pro 500](https://aiprice.club/market/category/gpt-pro-500) | ¥1340.00 | 456 | 1848 | [价格说明](docs/kawang/gpt-pro-500.md) |
| [GPT Free](https://aiprice.club/market/category/gpt-free) | ¥0.02 | 392 | 1314 | [价格说明](docs/kawang/gpt-free.md) |
| [KYC](https://aiprice.club/market/category/kyc) | ¥49.50 | 268 | 1663 |  |
| [Claude Pro](https://aiprice.club/market/category/claude-pro) | ¥139.00 | 405 | 1076 | [价格说明](docs/kawang/claude-pro.md) |
| [Gemini Ultra 20x](https://aiprice.club/market/category/gemini-ultra-20x) | ¥184.50 | 420 | 1241 | [价格说明](docs/kawang/gemini-ultra-20x.md) |
| [Gemini Ultra 5x](https://aiprice.club/market/category/gemini-ultra-5x) | ¥203.50 | 429 | 1235 | [价格说明](docs/kawang/gemini-ultra-5x.md) |
| [GPT Go](https://aiprice.club/market/category/gpt-go) | ¥26.00 | 457 | 1170 | [价格说明](docs/kawang/gpt-go.md) |
| [GPT Team 5x](https://aiprice.club/market/category/gpt-team-5x) | ¥25.00 | 247 | 376 | [价格说明](docs/kawang/gpt-team-5x.md) |
| [Gemini](https://aiprice.club/market/category/gemini) | ¥7.59 | 320 | 661 | [价格说明](docs/kawang/gemini.md) |
| [Claude Max 5x](https://aiprice.club/market/category/claude-max-5x) | ¥490.00 | 335 | 911 | [价格说明](docs/kawang/claude-max-5x.md) |
| [iCloud 邮箱](https://aiprice.club/market/category/icloud) | ¥0.02 | 310 | 668 |  |
| [Claude Max 20x](https://aiprice.club/market/category/claude-max-20x) | ¥1170.00 | 287 | 818 | [价格说明](docs/kawang/claude-max-20x.md) |
| [Grok Plus](https://aiprice.club/market/category/grok-plus) | ¥46.50 | 349 | 792 | [价格说明](docs/kawang/grok-plus.md) |
| [Grok Premium](https://aiprice.club/market/category/grok-premium) | ¥120.00 | 323 | 582 | [价格说明](docs/kawang/grok-premium.md) |
| [Claude Free](https://aiprice.club/market/category/claude-free) | ¥0.90 | 217 | 503 | [价格说明](docs/kawang/claude-free.md) |
| [Grok Ultra](https://aiprice.club/market/category/grok-ultra) | ¥558.00 | 274 | 582 | [价格说明](docs/kawang/grok-ultra.md) |
| [Grok Super](https://aiprice.club/market/category/grok-super) | ¥404.00 | 260 | 530 | [价格说明](docs/kawang/grok-super.md) |
| [虚拟卡](https://aiprice.club/market/category/vcc) | ¥6.00 | 109 | 474 |  |
| [Cursor](https://aiprice.club/market/category/cursor) | ¥49.90 | 154 | 347 | [价格说明](docs/kawang/cursor.md) |
| [Claude](https://aiprice.club/market/category/claude) | ¥12.50 | 151 | 353 | [价格说明](docs/kawang/claude.md) |
| [Gemini Plus](https://aiprice.club/market/category/gemini-plus) | ¥16.00 | 168 | 194 | [价格说明](docs/kawang/gemini-plus.md) |
| [TikTok](https://aiprice.club/market/category/tiktok) | ¥2.76 | 82 | 164 |  |
| [Grok Free](https://aiprice.club/market/category/grok-free) | ¥0.02 | 148 | 120 | [价格说明](docs/kawang/grok-free.md) |
| [X](https://aiprice.club/market/category/x) | ¥2.50 | 59 | 113 |  |
| [Apple ID](https://aiprice.club/market/category/apple-id) | ¥4.90 | 21 | 126 |  |
| [Telegram](https://aiprice.club/market/category/telegram) | ¥0.18 | 45 | 116 |  |
| [SuperGrok Heavy](https://aiprice.club/market/category/supergrok-heavy) | ¥396.00 | 31 | 7 | [价格说明](docs/kawang/supergrok-heavy.md) |
| [Grok](https://aiprice.club/market/category/grok) | ¥0.06 | 47 | 59 | [价格说明](docs/kawang/grok.md) |
| [Claude Team](https://aiprice.club/market/category/claude-team) | ¥1230.00 | 10 | 23 | [价格说明](docs/kawang/claude-team.md) |
| [Copilot](https://aiprice.club/market/category/copilot) | ¥1.00 | 11 | 14 | [价格说明](docs/kawang/copilot.md) |
| [PayPal](https://aiprice.club/market/category/paypal) | ¥8.00 | 11 | 6 |  |
| [X Premium](https://aiprice.club/market/category/x-premium) | ¥85.00 | 5 | 2 |  |

## 官方订阅哪个地区最便宜

2026-12-16 的数据。官网直购价和 App Store 内购价，按当日汇率折算人民币。点套餐名看全部地区排名。

| 订阅 | 美区 | 最便宜地区 | 地区数 | 说明 |
| --- | --- | --- | --- | --- |
| [GPT Go](https://aiprice.club/official-price/gpt-go) | $8.00（约 ¥54） | 埃及官网 EGP 220.00（约 ¥27） | 233 | [各国价格](docs/official/gpt-go.md) |
| [GPT Plus](https://aiprice.club/official-price/gpt-plus) | $20.00（约 ¥134） | 菲律宾 App Store ₱ 999.00（约 ¥104） | 233 | [各国价格](docs/official/gpt-plus.md) |
| [GPT Pro 100 (GPT Pro 5x)](https://aiprice.club/official-price/gpt-pro-100) | $100.00（约 ¥670） | 墨西哥官网 MX$1,700.00（约 ¥574） | 233 | [各国价格](docs/official/gpt-pro-100.md) |
| [GPT Pro 200 (GPT Pro 20x)](https://aiprice.club/official-price/gpt-pro-200) | $200.00（约 ¥1340） | 菲律宾 App Store ₱ 9,990.00（约 ¥1044） | 233 | [各国价格](docs/official/gpt-pro-200.md) |
| [GPT Pro 500](https://aiprice.club/official-price/gpt-pro-500) | $500.00（约 ¥3351） | 墨西哥官网 MX$8,500.00（约 ¥2869） | 233 | [各国价格](docs/official/gpt-pro-500.md) |
| [Claude Pro](https://aiprice.club/official-price/claude-pro) | $20.00（约 ¥134） | 巴基斯坦 App Store Rs 4,900.00（约 ¥119） | 237 | [各国价格](docs/official/claude-pro.md) |
| [Claude Max 5x (Max $100)](https://aiprice.club/official-price/claude-max-5x) | $100.00（约 ¥670） | 巴西官网 R$550.00（约 ¥640） | 237 | [各国价格](docs/official/claude-max-5x.md) |
| [Claude Max 20x (Ultra)](https://aiprice.club/official-price/claude-max-20x) | $200.00（约 ¥1340） | 巴西官网 R$1,100.00（约 ¥1279） | 237 | [各国价格](docs/official/claude-max-20x.md) |
| [Gemini Plus](https://aiprice.club/official-price/gemini-plus) | $4.99（约 ¥33） | 巴西 App Store R$ 24,99（约 ¥29） | 167 | [各国价格](docs/official/gemini-plus.md) |
| [Gemini Pro](https://aiprice.club/official-price/gemini-pro) | $19.99（约 ¥134） | 巴西 App Store R$ 96,90（约 ¥113） | 170 | [各国价格](docs/official/gemini-pro.md) |
| [Gemini Ultra 5x](https://aiprice.club/official-price/gemini-ultra-5x) | — | 几内亚比绍 App Store USD 99.99（约 ¥669） | 12 | [各国价格](docs/official/gemini-ultra-5x.md) |
| [Gemini Ultra 20x](https://aiprice.club/official-price/gemini-ultra-20x) | $199.99（约 ¥1340） | 乌兹别克斯坦 App Store USD 149.99（约 ¥1003） | 112 | [各国价格](docs/official/gemini-ultra-20x.md) |
| [Grok Plus](https://aiprice.club/official-price/grok-plus) | $8.00（约 ¥54） | 美国官网 $8.00（约 ¥54） | 1 | [各国价格](docs/official/grok-plus.md) |
| [Grok Premium (SuperGrok)](https://aiprice.club/official-price/grok-premium) | $30.00（约 ¥201） | 土耳其 App Store ₺1.299,99（约 ¥170） | 158 | [各国价格](docs/official/grok-premium.md) |
| [Grok Super](https://aiprice.club/official-price/grok-super) | $100.00（约 ¥670） | 加拿大 App Store $129.00（约 ¥599） | 161 | [各国价格](docs/official/grok-super.md) |
| [Grok Ultra](https://aiprice.club/official-price/grok-ultra) | $200.00（约 ¥1340） | 美国官网 $200.00（约 ¥1340） | 1 | [各国价格](docs/official/grok-ultra.md) |
| [SuperGrok Heavy](https://aiprice.club/official-price/supergrok-heavy) | $300.00（约 ¥2011） | 菲律宾 App Store ₱ 14,990.00（约 ¥1566） | 133 | [各国价格](docs/official/supergrok-heavy.md) |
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
| [data/kawang-lowest.csv](data/kawang-lowest.csv) · [.json](data/kawang-lowest.json) | 当天各商品卡网有货最低价、店铺数、有货报价数 |
| [data/official-price.csv](data/official-price.csv) · [.json](data/official-price.json) | 当天各官方订阅的美区价、最便宜地区和折合人民币 |
| [data/history/kawang-lowest.csv](data/history/kawang-lowest.csv) | 每天一份的卡网最低价历史（从 2026-10-28 起） |
| [data/history/official-price.csv](data/history/official-price.csv) | 每天一份的官方订阅最低地区价历史 |

字段说明：

| 字段 | 含义 |
| --- | --- |
| `date` | 数据日期（北京时间） |
| `product` / `plan` | 标准商品名 / 官方订阅套餐名 |
| `url` | AI价网对应页面 |
| `lowest_cny` | 卡网有货最低价，人民币 |
| `shops` | 有该商品报价的店铺数 |
| `in_stock_offers` | 有货报价条数 |
| `us_price` | 美区价格（括号里是人民币折算） |
| `cheapest_region` | 最便宜的地区、渠道（官网或 App Store）和当地价格 |
| `cheapest_cny` | 最便宜地区折合人民币，取整 |
| `regions` | 该套餐有价格的国家和地区数 |

JSON 文件和同名 CSV 内容相同，外面多一层 `source`、`license`、`updated_at`、`count`、`fields`，数字字段是数字类型：

```bash
curl -s https://raw.githubusercontent.com/AIprice-club/aiprice/main/data/kawang-lowest.json
```

数据以 [CC BY 4.0](LICENSE) 发布：可以自由转载、做图、商用，但须注明来源“AI价网（aiprice.club）”并附 https://aiprice.club/ 链接。`scripts/` 下的脚本以 [MIT](scripts/LICENSE) 发布。网站源码不在本仓库。

## 姊妹站 TokenPrice

[TokenPrice（tokenprice.cc）](https://tokenprice.cc/)是 API 中转站比价站：收录 3,974 家在线中转站，按实际倍率（充值倍率 × 分组倍率）给 Claude、GPT（Codex）、Gemini 等模型排名，另有 [Claude Code 中转站榜](https://tokenprice.cc/relay/claude-code)。它的开放数据仓库是 [tokenprice-cc/ai-coding-prices](https://github.com/tokenprice-cc/ai-coding-prices)。

## 常见问题

**卡网是什么？** 卡网（发卡网）是自动发货的虚拟商品网店，AI 卡网主要卖 ChatGPT、Claude、Gemini、Grok 的成品号、代充和 Team 车位。详见[卡网是什么、靠不靠谱](https://aiprice.club/guide/what-is-kawang)。

**ChatGPT Plus 在卡网多少钱？** 见上表 GPT Plus 一行；成品号、代充、车位价格差别很大，[ChatGPT Plus 各种买法价格对比](https://aiprice.club/guide/chatgpt-plus-price)里有详细说明。

**AI价网卖东西吗？** 不卖。AI价网只做比价和导航，不参与交易，最终价格以商家页面为准。

**价格不对、想收录店铺怎么办？** 在网站右上角点“收录”提交，或加 [QQ 群 1098552535](https://qm.qq.com/q/8iSAYJpjLG)，也可以在本仓库开 Issue。

## Star 趋势

如果这些数据对你有用，请点个 Star，方便以后找到，也让更多人看到。

<a href="https://star-history.com/#AIprice-club/aiprice&Date"><img src="https://api.star-history.com/svg?repos=aiprice-club/aiprice&type=Date" alt="Star 趋势" width="600"></a>

## English summary

[AIPrice (aiprice.club)](https://aiprice.club/en) compares AI subscription prices for Chinese users. It tracks 2,009 Chinese card shops (卡网) reselling ChatGPT, Claude, Gemini and Grok accounts and top-ups (83,245 offers, crawled hourly), and official subscription prices for 18 plans in 244 countries and regions (official websites and the App Store, refreshed every 12 hours). This repository is updated daily by GitHub Actions with CSV and JSON snapshots: the lowest in-stock card-shop price per product, and the cheapest country for each official plan. Data is licensed under CC BY 4.0 (credit "AIPrice, aiprice.club"); scripts are MIT. For AI agents there is an MCP server, [aiprice-mcp](https://github.com/AIprice-club/aiprice-mcp), and every page has a Markdown version listed in [llms.txt](https://aiprice.club/llms.txt). AIPrice only compares prices and sells nothing; the seller's page is authoritative.
