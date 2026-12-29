# ProductIQ
AI-powered product assistant that answers user questions using information stored in a Databricks table.

**Project Overview**
ProductIQ is a Generative AI-powered product search application that uses Retrieval-Augmented Generation (RAG) to answer natural language queries over an e-commerce product catalog.

The system processes 20,000 product records using PySpark, transforms semi-structured product information into searchable text, generates vector embeddings and retrieves contextually relevant products using Databricks Vector Search.

Retrieved product information is supplied to a Large Language Model (LLM) to generate context-aware responses grounded in the product catalog.

**Problem Statement**
Traditional keyword-based e-commerce search systems can struggle to understand user intent, contextual preferences and natural language queries.

For example, a user might search for:
I'm looking for comfortable cotton clothing for women suitable for summer.

A keyword-based search may overlook relevant products when their descriptions use different terminology.

ProductIQ addresses this problem through:
- Semantic understanding of natural language queries.
- Vector-based product retrieval.
- Context-aware response generation.
- Grounding LLM responses in retrieved product information.
