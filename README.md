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

**Key Features**
- Large-scale product data preprocessing using PySpark.
- Cleaning and extraction of semi-structured product specifications.
- Text chunking for embedding generation.
- Vector embedding generation and indexing.
- Semantic similarity search using Databricks Vector Search.
- Retrieval-Augmented Generation (RAG).
- Context-aware prompt engineering.
- LLM-based product query answering.
- Modular and reusable Python utilities.


**Tech Stack**
Technology	          Purpose
Python	              Core application development
PySpark	              Distributed data processing
Databricks	          Data and AI development platform
Delta Lake	          Structured data storage
Databricks            Vector Search	Vector indexing and semantic retrieval
Embedding Model	      Conversion of text into vector representations
Large Language Model	Context-aware response generation
Databricks SDK	      Programmatic interaction with Databricks services
Git & GitHub	        Version control



**Dataset Description**
ProductIQ uses an e-commerce dataset containing 20,000 product records.

Dataset Features
Column	Description
uniq_id	Unique product identifier
product_name	Name of the product
product_category_tree	Product category hierarchy
retail_price	Original product price
discounted_price	Discounted selling price
description	Product description
brand	Product brand
product_specifications	Semi-structured product attributes
product_rating	Product rating
