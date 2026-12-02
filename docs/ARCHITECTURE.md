# System Architecture

## 1. Overview

The AI-Enabled Intelligent Learning & Course Recommendation Platform follows a modular architecture.

It contains three primary services:

- Frontend application
- Backend API
- AI recommendation service

PostgreSQL stores application data, Redis supports caching, and Meilisearch provides course search.

## 2. Architecture Diagram

```text
             STUDENT / INSTRUCTOR / ADMIN
                         |
                         v
                NEXT.JS FRONTEND
                   Port 3000
                         |
                         v
                  NESTJS API
                   Port 3001
                         |
          +--------------+--------------+
          |              |              |
          v              v              v
      PostgreSQL       Redis       Meilisearch
       Database        Cache         Search
          |
          v
    User and Course Data
          |
          v
   Python FastAPI Recommendation
              Service
             Port 8000
                 |
                 v
        Recommendation Results
                 |
                 v
           NEXT.JS FRONTEND
