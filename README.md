# Pharma Decision Intelligence Agent

This project implements a GenAI-powered decision intelligence agent that recommends which pharma SKUs to prioritize based on quantitative and qualitative signals.

## Problem
Pharma distributors must decide which SKUs to push each month using:
- Sales trends
- Stock levels
- Growth signals
- Market guidelines

This agent answers business questions like:
"Which SKUs should we push next month in Delhi NCR and why?"

## Features
- Multi-step reasoning agent
- Tool calling architecture
- Retrieval-Augmented Generation (RAG)
- Quantitative + qualitative signal fusion
- Structured decision output

## Tech Stack
- Python
- LangChain
- OpenAI API
- FAISS vector store
- Streamlit UI

## How to Run

1. Install dependencies: pip install -r requirements.txt
2. Set API key: OPENAI_API_KEY="your api key"
3. Run app: streamlit run app.py


## Example Questions
- Which SKUs should we push next month?
- Which SKUs are risky to stock?
- What should we prioritize next quarter?

## Agent Flow
User → Agent → Tools → Reasoning → Recommendation

## Tools Used
- Sales analysis tool
- Retrieval tool (RAG)
- Risk & tradeoff tool

## Future Improvements
- Forecasting models
- Real-time data integration
- Multi-agent workflow
