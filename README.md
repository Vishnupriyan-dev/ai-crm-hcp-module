# AI-First CRM HCP Interaction Module

# Project Overview
This project implements an AI-first CRM module for logging interactions with Healthcare Professionals (HCPs).  
Users can log interactions either through a structured form or a conversational interface.

The system uses a LangGraph agent powered by Groq LLM to interpret user input and trigger appropriate tools for CRM operations.

## Tech Stack
- Frontend: React + Redux
- Backend: Python FastAPI
- AI Agent Framework: LangGraph
- LLM: Groq (gemma2-9b-it)
- Database: SQL

## Architecture Flow
User Interface (React)  
→ FastAPI Backend  
→ LangGraph Agent  
→ LLM reasoning  
→ Tool execution  
→ Database storage

## LangGraph Tools
1. Log Interaction – captures HCP interaction details and stores them in the database.
2. Edit Interaction – allows updating previously logged interaction records.
3. Fetch Interaction – retrieves previous interaction history.
4. Generate Summary– summarizes discussion with the HCP.
5. Suggest Follow-up – recommends next actions for the sales representative.

## Setup Instructions
1. Clone the repository
2. Install dependencies for frontend and backend
3. Configure environment variables (Groq API key and database)
4. Run FastAPI backend
5. Start React frontend

## Purpose of the Project
This assignment demonstrates how AI agents can assist CRM workflows by interpreting conversational inputs and automating interaction logging for field representatives.