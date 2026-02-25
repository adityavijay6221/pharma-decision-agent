# Technical Documentation

## Problem Framing
Pharma distributors need to decide which SKUs to prioritize using both quantitative data (sales, growth, stock) and qualitative context (guidelines, trends).

## Data Used
Simulated datasets:
- sales_data.csv
- guideline documents
- doctor notes
- market trends

## Agent Flow
1. User enters business question
2. Agent calls sales analysis tool
3. Agent retrieves contextual documents
4. Agent evaluates risks
5. LLM synthesizes recommendation

## Design Decisions
- Used RAG instead of fine-tuning for dynamic knowledge
- Modular tools for clarity
- Streamlit UI for demonstration

## Tradeoffs
- Used simulated data instead of live APIs
- Single-agent design instead of multi-agent system

## Improvements (if more time)
- Add demand forecasting model
- Add confidence scoring
- Add dashboard visualization