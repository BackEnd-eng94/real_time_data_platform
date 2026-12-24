# Real-Time Data Platform

A Python-driven ETL platform designed to extract data from external REST APIs, transform and process records, and load structured data into PostgreSQL.

The platform integrates Python-based data processing, relational database management and an interactive Streamlit dashboard to demonstrate an end-to-end data engineering workflow.

## Technology Stack

- **Python** – Data extraction, transformation, processing and loading
- **PostgreSQL** – Relational database and persistent data storage
- **Psycopg 3** – Python–PostgreSQL connectivity adapter
- **Streamlit** – Interactive dashboard and pipeline monitoring
- **SQL** – Database operations and data management
- **Docker** – Application containerisation and deployment
- **Git / GitHub** – Version control and source code management

## Key Capabilities

- REST API integration and data extraction using Python.
- Data transformation, processing and structuring using Python.
- Automated data loading into PostgreSQL.
- Database connectivity and interaction.
- Relational data persistence and database management.
- Pipeline execution monitoring and error handling.
- Interactive data visualisation through Streamlit.
- Docker-based application deployment.

## Architecture

**REST API → Python Data Extraction → Python Data Transformation → Python Data Loading → PostgreSQL → Streamlit Dashboard**

## Running with Docker

### Prerequisites

- Docker Desktop installed and running.
- PostgreSQL installed and running on the host computer.
- Application dependencies specified in `requirements.txt`.

### 1. Configure Environment Variables

Create a `details.env` file in the project root directory:

```env
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=host.docker.internal
DB_PORT=your_postgresql_port
```

Replace the placeholder values with your PostgreSQL credentials and configuration.

**Important:**
- Do not put spaces around the `=` sign.
- `host.docker.internal` allows the Docker container to connect to PostgreSQL running on the host computer.
- `DB_PORT` should match the port on which PostgreSQL is listening (commonly `5432`, `5433`, or another configured port).
- Keep `details.env` private. Do not commit it to GitHub.

### 2. Build the Docker Image

From the project root directory:

```bash
docker build -t etlpipelineimage .
```

### 3. Run the Docker Container

```bash
docker run -it --name etlcontainer --env-file details.env -p 8000:8000 etlpipelineimage
```

### 4. Access the Dashboard

Open your browser and navigate to:

http://localhost:8000

## Project Status

Under active development.

---

## Copyright

Copyright © 2026. All rights reserved.

The source code, project structure, and original implementation of this project are the intellectual property of the author.

Unauthorised copying, redistribution, modification, or commercial use of this project is prohibited without prior written permission.
