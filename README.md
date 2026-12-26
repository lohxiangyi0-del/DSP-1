# DSP-1: Agentic Generative BI for Explainable Subscriber Churn Analytics

Appendix and prototype artifacts for **Data Science Project I (DSP-1)** at Universiti Malaysia Pahang Al-Sultan Abdullah (UMPSA), contextualised around **TM Credence's Cortex 360 Subscriber Insights** (using a synthetic Malaysian telecommunications subscriber dataset rather than live customer data)

## Repository Structure

- `Agentic GenBI Framework/` — Agent orchestration, tool-calling definitions, and prototype GenBI workflow files.
- `Semantic Model/` — Lightweight governed semantic model definitions, business metrics, and table/attribute relationships.
- `dsp_data_cleaning_.py` — Data preparation and cleaning script for the subscriber snapshot dataset.

## Overview

This repository supports a four-layer prototype architecture (**Data & Model → Semantic Layer → Agent Layer → Presentation Layer**):

- **Predictive & Explainability Scope:** Time-aware subscriber churn modelling (3-month prediction horizon, $H = 3$) with Logistic Regression baseline vs. AutoML candidate comparison and SHAP-based segment-level attribution (treated as model-based associations, not causal proof).
- **Governed Semantic Layer:** Centralises business definitions, metrics, and relationships so dashboards and the agent query consistent outputs.
- **Agentic GenBI:** Gemini-powered tool orchestration across semantic-layer querying, churn-risk scoring, SHAP explanation, and visualisation, with out-of-scope rejection and evaluation on tool selection, accuracy, and groundedness.
