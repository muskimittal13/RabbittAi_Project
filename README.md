# Sales Insight Automator

## Overview
Sales Insight Automator is a full-stack prototype that allows a user to upload a CSV/XLSX sales data file, generate an AI-powered executive summary, and send that summary directly to a recipient email.

## Tech Stack
- Frontend: React + Vite
- Backend: FastAPI
- AI Provider: Groq
- Email Service: Resend
- Containerization: Docker + Docker Compose
- CI/CD: GitHub Actions
- Deployment: Vercel/Netlify (frontend), Render (backend)

## Features
- Upload `.csv` and `.xlsx` files
- AI-generated executive sales summary
- Email delivery to recipient
- Swagger/OpenAPI docs at `/docs`
- Dockerized local development
- Pull request validation with GitHub Actions

## Local Setup

### 1. Clone the repository
```bash
git clone <your-repo-link>
cd sales-insight-automator