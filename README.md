# AI-Enhanced Multi-Region Business Data Extraction Pipeline

## Overview

This project is a modular, production-style web data extraction pipeline designed to scrape, validate, structure, and enrich business data from dynamic web sources.

It demonstrates:

- Infinite scroll handling
- Multi-region hierarchical extraction
- Robust detail-page parsing
- Data validation & cleaning
- Failure logging & retry workflows
- LLM-based semantic enrichment using Gemini

The system simulates a hybrid AI + human workflow where structured web data is collected and then enriched using Large Language Models.

---

## Architecture

Regions → Listings → Detail Pages → Cleaning → Validation → AI Enrichment

### Hierarchical Structure

Region  
&nbsp;&nbsp;&nbsp;&nbsp;→ City  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Locality  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Business  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;→ Structured Attributes  

---

## Key Features

### 1. Infinite Scroll Handling
- Slow human-like scrolling
- Dynamic content loading detection
- Result cap control (100 listings)

### 2. Multi-Region Extraction
Supports extraction across multiple regions:
- Delhi
- Noida
- Ghaziabad

### 3. Detail Page Extraction
- Retry mechanism (configurable)
- Timeout handling
- Fallback-safe element extraction
- Structured field mapping

### 4. Hierarchical Address Parsing
Extracts:
- Locality
- City
- State (normalized)
- PIN Code (regex-based)

Handles varied and inconsistent address formats.

### 5. Data Cleaning & Validation
- Duplicate removal
- Rating normalization
- Phone normalization
- Schema validation
- Validation report generation

### 6. Failure Logging & Recovery
- Structured logging of failed URLs
- Retry mechanism for failed detail pages
- Recovery output file generation

### 7. LLM Semantic Enrichment (Gemini API)
Enriches structured data with:
- Cuisine Type
- Restaurant Category
- Price Tier
- Likely Customer Type

Implements:
- Strict JSON prompting
- Batch limiting (free-tier safe)
- Error handling
- Structured schema validation

---

## Output Files

output/
│
├── raw_data.json
├── cleaned_data.csv
├── validation_report.txt
├── enriched_data.csv
├── failed_urls.json
├── recovered_data.json


---

## Technologies Used

- Python
- Selenium
- Pandas
- Regex
- JSON
- Google Gemini API
- Modular pipeline architecture

---

## Production-Oriented Design Elements

- Modular separation (scraper / processor / enrichment)
- Fault-tolerant extraction
- Structured logging
- Retry workflow
- Controlled AI integration
- Scalable region-based extraction

---

## How to Run

1. Install dependencies: pip install selenium pandas google-genai

2. Set your Gemini API key securely (recommended via environment variable).

3. Run:


---

## Example Enriched Output Schema

| name | region | locality | city | state | rating | cuisine_type | price_tier |
|------|--------|----------|------|-------|--------|--------------|------------|

---

## Project Purpose

This pipeline was built to demonstrate:

- End-to-end web extraction workflows
- Hierarchical data modeling
- Data quality enforcement
- Hybrid AI + human structured enrichment systems

It is designed to simulate real-world AI data preparation pipelines where structured web data is collected and semantically enhanced for downstream analytics or AI applications.

---

## Future Improvements

- Parallel extraction
- Proxy integration
- Adaptive selector detection
- Database integration
- Queue-based distributed scraping
- Resume-safe LLM enrichment

---

## Author

Harinder Baweja  
Data Engineering & AI Automation Enthusiast
