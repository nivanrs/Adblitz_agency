# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a marketing campaign data analysis project for **Adblitz Agency** (associated with windata.id). The repository contains a dataset of digital advertising campaign performance metrics used for analysis and reporting.

## Dataset

**Location:** `dataset/data.csv` (also available as `dataset/data.xlsx`)

**Schema:**
| Column | Type | Description |
|--------|------|-------------|
| CampaignID | string | Unique campaign identifier (e.g. `CMP_0522`) |
| Channel | string | Ad platform: `Facebook`, `Google Ads`, `Instagram`, `TikTok` |
| Date | date (YYYY-MM-DD) | Campaign date |
| Impressions | integer | Total ad impressions |
| Clicks | integer | Total clicks |
| Spend | integer | Ad spend in IDR (Indonesian Rupiah) |
| Conversions | integer | Total conversions |
| Revenue | integer | Revenue generated in IDR |

**Dataset characteristics:**
- 1,000 campaign records
- Date range: 2025-01-01 to 2026-05-25
- 4 channels: Facebook, Google Ads, Instagram, TikTok

## Reference Document

`Marketing Campaign - windata.id.pdf` — Contains the project brief, requirements, or analysis specifications for this campaign dataset.

## Derived Metrics

When computing campaign performance, common derived metrics from this dataset:
- **CTR** (Click-Through Rate) = Clicks / Impressions
- **CPC** (Cost Per Click) = Spend / Clicks
- **CPA** (Cost Per Acquisition) = Spend / Conversions
- **ROAS** (Return on Ad Spend) = Revenue / Spend
- **CVR** (Conversion Rate) = Conversions / Clicks
