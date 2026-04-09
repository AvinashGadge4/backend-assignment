\# Backend Developer Assignment



\## Overview

This project implements a simple data pipeline using:

\- Flask (Mock API)

\- FastAPI (Data ingestion service)

\- PostgreSQL (Database)

\- Docker \& Docker Compose



\## Architecture

Flask API → FastAPI → PostgreSQL



\## Features

\- Paginated customer API (Flask)

\- Data ingestion with pagination handling

\- Upsert logic (insert/update)

\- REST APIs for querying data

\- Dockerized services



\## How to Run



1\. Start Docker Desktop



2\. Run:

&#x20;  docker-compose up --build



3\. Access APIs:



Flask:

http://localhost:5000/api/customers?page=1\&limit=5



FastAPI:

http://localhost:8000/api/customers?page=1\&limit=5



4\. Ingest data:

&#x20;  curl -X POST http://localhost:8000/api/ingest



\## Tech Stack

\- Python

\- Flask

\- FastAPI

\- SQLAlchemy

\- PostgreSQL

\- Docker

