# zertax Regulatory, US Tariffs & Voluntary Carbon MCP Server

[![zertax Regulatory, Tariffs & Carbon MCP connector](https://glama.ai/mcp/connectors/io.github.AndyTertzakian/zertax-regulatory-tariffs-carbon-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.AndyTertzakian/zertax-regulatory-tariffs-carbon-mcp)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-io.github.AndyTertzakian%2Fzertax--regulatory--tariffs--carbon--mcp-blue)](https://registry.modelcontextprotocol.io/v0/servers?search=zertax-regulatory-tariffs-carbon-mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Hosted **Streamable HTTP MCP server**, **REST JSON API**, **n8n automation templates**, and **free 2026 sample datasets** for provenance-stamped North American regulatory, corporate ownership, US tariff duty, and voluntary carbon market data.

> Every returned record carries explicit provenance metadata (`_source`, `_source_url`, `_scraped_at`, `_schema_version`) and auditable refusal rows instead of hallucinated text.

---

## Included Data Tools (Non-Energy Public Registries)

| Tool / Dataset | Official Upstream Source | Key Use Cases | Live Store & MCP | Free 2026 Sample CSV |
| --- | --- | --- | --- | --- |
| **SEC Form 10-K Exhibit 21 Subsidiaries** | SEC EDGAR (`EX-21*`) | KYB/AML entity resolution, offshore/Delaware mapping, M&A due diligence | [Apify Actor](https://apify.com/zertax/sec-edgar-exhibit-21-subsidiaries-mcp) | [`samples/sec_exhibit21_...csv`](samples/sec_exhibit21_corporate_trees_2026_sample.csv) · [Kaggle](https://www.kaggle.com/datasets/tertzak/sec-exhibit-21-corporate-subsidiaries-2026) · [Hugging Face](https://huggingface.co/datasets/Zartaks/sec-exhibit-21-corporate-subsidiaries-2026) |
| **US Census FT-900 HS10 Trade & Tariff Duties** | US Census Bureau International Trade API | Effective tariff burden (`CAL_DUT_MO`), Section 301/USMCA analysis, supply-chain risk | [Apify Actor](https://apify.com/zertax/us-census-hs-trade-tariffs-mcp) | [`samples/us_census_hs10_...csv`](samples/us_census_hs10_tariff_duties_2026_sample.csv) · [Kaggle](https://www.kaggle.com/datasets/tertzak/us-census-hs10-tariff-duties-2026) · [Hugging Face](https://huggingface.co/datasets/Zartaks/us-census-hs10-tariff-duties-2026) |
| **Verra VCS Carbon Credit Registry (2026 Platts RaaS)** | Verra Public Carbon Registry | Corporate offset tracking, VCU retirements/issuances, vintage & methodology analytics | [Apify Actor](https://apify.com/zertax/verra-carbon-registry-mcp) | [`samples/verra_vcs_...csv`](samples/verra_vcs_carbon_retirements_2026_sample.csv) · [Kaggle](https://www.kaggle.com/datasets/tertzak/verra-vcs-carbon-credit-retirements-2026) · [Hugging Face](https://huggingface.co/datasets/Zartaks/verra-vcs-carbon-credit-retirements-2026) |
| **Canadian SEC MJDS Form 40-F & 6-K Filings** | SEC EDGAR (MJDS Canadian Issuers) | Auto-classified AIF, MD&A, NI 43-101 & NI 51-101 exhibits + clean text extraction | [Apify Actor](https://apify.com/zertax/canadian-sec-40f-6k-filings-mcp) | [`samples/canadian_mjds_...csv`](samples/canadian_mjds_40f_6k_filings_2026_sample.csv) · [Kaggle](https://www.kaggle.com/datasets/tertzak/canadian-sec-40f-6k-ni-43-101-filings-2026) · [Hugging Face](https://huggingface.co/datasets/Zartaks/canadian-sec-40f-6k-ni-43-101-filings-2026) |

Additional live Apify MCP tools in the same non-energy suite ([apify.com/zertax](https://apify.com/zertax)):
- **Gold Standard Impact Registry:** https://apify.com/zertax/gold-standard-carbon-registry-mcp
- **EPA & ECCC GHGRP Facility Emissions:** https://apify.com/zertax/epa-eccc-ghgrp-emissions-mcp
- **US CFTC Commitments of Traders (COT):** https://apify.com/zertax/us-cftc-cot-futures-mcp
- **US EPA ECHO Enforcement & Compliance:** https://apify.com/zertax/us-epa-echo-enforcement-mcp

---

## Full 2026 Excel / CSV / JSONL Data Packs (No Code)

Need the full, audit-ready multi-sheet `.xlsx`, UTF-8 `.csv`, and `.jsonl` snapshots right now without writing code or configuring API keys? Download directly from **[Zartaks Data on Gumroad](https://zartaks.gumroad.com)**:

| 2026 Full Pack | Records Included | Formats | Direct Download |
| --- | --- | --- | --- |
| **S&P 100 SEC 10-K Exhibit 21 Subsidiaries** | 3,433 verified subsidiaries (28 S&P 100 filers) | Multi-sheet `.xlsx`, `.csv`, `.jsonl`, SHA-256 | [$39 on Gumroad](https://zartaks.gumroad.com/l/sec-exhibit-21-sp100-2026) |
| **Verra VCS Carbon Credit Retirements Tape** | 2,500 live batches (5.98M tCO2e) | Multi-sheet `.xlsx`, `.csv`, `.jsonl`, SHA-256 | [$39 on Gumroad](https://zartaks.gumroad.com/l/verra-vcs-carbon-retirements-2026) |
| **US Census FT-900 HS10 Tariff Duties (8 Sectors)** | 1,670 commercial rows ($14.89B imports / $1.37B duties) | Multi-sheet `.xlsx`, `.csv`, `.jsonl`, SHA-256 | [$39 on Gumroad](https://zartaks.gumroad.com/l/us-census-hs10-tariff-duties-2026) |
| **Complete All-4 Master Bundle (+ Canadian 40-F/6-K)** | **7,767 total verified records** (All 4 Packs — Save $77) | Multi-sheet `.xlsx`, `.csv`, `.jsonl`, SHA-256 | [$79 on Gumroad](https://zartaks.gumroad.com/l/north-america-regulatory-tariff-carbon-bundle-2026) |

---

## 1-Click MCP Setup (Claude Desktop, Cursor, VS Code)

Add our hosted **Streamable HTTP** endpoint (no local runtime, no Docker, no API key setup for upstream SEC/Verra):

```json
{
  "mcpServers": {
    "zertax-regulatory-tariffs-carbon": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=zertax/sec-edgar-exhibit-21-subsidiaries-mcp,zertax/us-census-hs-trade-tariffs-mcp,zertax/verra-carbon-registry-mcp,zertax/canadian-sec-40f-6k-filings-mcp"
    }
  }
}
```

- **Official MCP Registry ID:** `io.github.AndyTertzakian/zertax-regulatory-tariffs-carbon-mcp`
- **Glama Connector Page:** https://glama.ai/mcp/connectors/io.github.AndyTertzakian/zertax-regulatory-tariffs-carbon-mcp

---

## REST JSON API (RapidAPI Hub)

Prefer standard REST JSON over MCP? All four primary endpoints are available behind one API key on RapidAPI Hub (free Basic tier + Pro/Ultra/Mega plans):

- **RapidAPI Hub:** https://rapidapi.com/andy.tertzakian/api/sec-exhibit-21-subsidiaries-us-tariffs-verra-carbon-api
- `GET /v1/sec/exhibit-21/subsidiaries` — Parent-to-subsidiary legal trees & jurisdictions
- `GET /v1/census/tariffs` — Monthly HS10/HS6 imports, customs value, CIF & calculated duties
- `GET /v1/verra/registry` — Verra 2026 projects, issuances, retirements, holdings & cancellations
- `GET /v1/sec/canadian-filings` — Canadian Form 40-F & 6-K classified filings & exhibits

See [`examples/python_quickstart.py`](examples/python_quickstart.py) for copy-paste Python usage.

---

## Turnkey n8n Workflows

Import either workflow JSON directly into **n8n** (*Workflows -> Import from File*):
- [`n8n-workflows/01-carbon-retirement-alerts.json`](n8n-workflows/01-carbon-retirement-alerts.json) — Daily Slack alerts for Verra VCS + Gold Standard retirements `>= 5,000 tCO2e`
- [`n8n-workflows/02-us-tariff-duty-spike-monitor.json`](n8n-workflows/02-us-tariff-duty-spike-monitor.json) — Weekly US Census HS10 effective tariff rate (`>= 15%`) Slack monitor

---

## Highlights from 2026 Live Sweeps

- **SEC Exhibit 21 (10 iconic S&P 100 2026 10-Ks — 1,345 subsidiaries):** Caterpillar (`414`, 76.1% non-US) and Johnson & Johnson (`400`) vs. Alphabet (`3` — all Delaware) show a **138x disclosure spread** under SEC Rule 1-02(w). Delaware accounts for **24.8%** (`333` entities) and 13 international holding hubs account for **15.6%** (`210` entities).
- **Verra VCS Retirements (1,000-batch Nov 2026 tape — 1.88M tCO2e):** Domestic carbon tax compliance blocks (Chile, Mexico, South Africa) are driving some of the largest single retirements, while **38.2%** of retired volume remains anonymous (`beneficial_owner: null`).
- **US Census HS10 Battery Imports (`HS 8507`, `>= $50K` shipments):** Live calculated duties show effective tariff burdens of **41.0%–43.5%** on Chinese HS `8507100030` imports vs. **12.5%** Japan and **0.0%** USMCA Canada.
