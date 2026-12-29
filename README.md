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

**Implementation Workflow**
Phase 1 – Environment Configuration
- Configure Databricks workspace resources.
- Initialize the Databricks Workspace Client.
- Configure catalog and schema names.
- Define source tables and vector index names.
- Configure embedding and LLM endpoints.
- Import reusable utility modules.
- 
Phase 2 – Data Ingestion and Preprocessing
Raw product information contains missing values, inconsistent formatting and semi-structured specifications that require cleaning before embedding generation.
The preprocessing pipeline performs:
- Data loading and schema inspection.
- Missing value handling.
- HTML tag removal.
- Product category cleaning.
- Product specification parsing.
- Data quality validation.
- Product text preparation.
  
Phase 3 – Text Chunking
Product text is divided into smaller chunks to prepare it for embedding generation and semantic retrieval.
Text chunking helps:
- Manage embedding model input limits.
- Preserve relevant product information.
- Retrieve focused contextual information.
- Control the amount of context supplied to the LLM.
  
Phase 4 – Embedding Generation and Vector Indexing
Product text chunks are converted into numerical vector representations using an embedding model.
The generated embeddings are indexed using Databricks Vector Search to support semantic retrieval.
- Embedding model name.
- Embedding dimensions.
- Vector search endpoint type.
- Vector index type.
- Primary key.
- Embedding source column.
- Synchronization mode.
  
Phase 5 – Semantic Similarity Search
The retrieval pipeline identifies product chunks that are semantically relevant to a user's query.
For example:

User query
Show me comfortable women's cycling shorts made of cotton.

Expected retrieval behavior

Retrieve products containing relevant attributes such as:
- Cotton or Cotton Lycra fabric.
- Cycling shorts.
- Women's clothing.
- Relevant product descriptions

Phase 6 – RAG Pipeline
The RAG pipeline integrates semantic retrieval with LLM-based response generation.
The pipeline consists of:
1. Query processing – Accepts a natural language product query.
2. Retrieval – Searches the vector index for relevant product chunks.
3. Context construction – Organizes retrieved product information.
4. Prompt engineering – Combines instructions, context and the user query.
5. LLM inference – Generates a response using the supplied context.
6. Response generation – Returns the generated product information.
   
Phase 7 – Prompt Engineering
For example:
You are an intelligent e-commerce product assistant.

Answer the user's question using only the provided
product information.

Instructions:
- Recommend only products present in the context.
- Do not invent product specifications or prices.
- Mention relevant product attributes.
- If sufficient information is unavailable,
  clearly state the limitation.

Context:
{context}

User Question:
{question}

**Installation and Setup**
Include instructions that allow another developer to reproduce your project.
Prerequisites
- Databricks workspace.
- Python and PySpark environment.
- Unity Catalog access.
- Databricks Vector Search access.
- Embedding model endpoint.
- LLM serving endpoint.
- Product dataset.




















