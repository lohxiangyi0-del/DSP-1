# DSP-1: Agentic Generative BI for Explainable Subscriber Churn Analytics

Appendix and prototype artifacts for **Data Science Project I (DSP-1)** at Universiti Malaysia Pahang Al-Sultan Abdullah (UMPSA), contextualised around **TM Credence's Cortex 360 Subscriber Insights** (using a synthetic Malaysian telecommunications subscriber dataset rather than live customer data)[cite: 1, 5, 61, 111].

## Repository Structure

- `Agentic GenBI Framework/` — Agent orchestration, tool-calling definitions, and prototype GenBI workflow files[cite: 111].
- `Semantic Model/` — Lightweight governed semantic model definitions, business metrics, and table/attribute relationships[cite: 40, 41, 83, 84, 111].
- `dsp_data_cleaning_.py` — Data preparation and cleaning script for the subscriber snapshot dataset[cite: 64, 111].

## Overview

This repository supports a four-layer prototype architecture (**Data & Model → Semantic Layer → Agent Layer → Presentation Layer**)[cite: 91, 93]:

- **Predictive & Explainability Scope:** Time-aware subscriber churn modelling (3-month prediction horizon, $H = 3$) with Logistic Regression baseline vs. AutoML candidate comparison and SHAP-based segment-level attribution (treated as model-based associations, not causal proof)[cite: 5, 17, 61, 73, 81, 83].
- **Governed Semantic Layer:** Centralises business definitions, metrics, and relationships so dashboards and the agent query consistent outputs[cite: 5, 83, 84, 92].
- **Agentic GenBI:** Gemini-powered tool orchestration across semantic-layer querying, churn-risk scoring, SHAP explanation, and visualisation, with out-of-scope rejection and evaluation on tool selection, accuracy, and groundedness[cite: 5, 86, 87, 89, 93].

## Notes & Limitations

- **Prototype & Synthetic Data:** Built for academic evaluation and demonstration; predictions represent statistical risk signals rather than automated individual decisions[cite: 5, 20, 61, 95].
- **Configuration:** Keep API keys and model identifiers externalised (e.g., environment variables or config files) rather than hardcoded in scripts.
- **File Naming Check:** `dsp_data_cleaning_.py` has a trailing underscore before `.py`—rename it if you plan to import it as a module[cite: 111].
