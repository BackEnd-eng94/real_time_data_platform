FROM python:3.12.5

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

CMD ["python", "-m", "streamlit", "run", "dashboard.py" , "--server.address=0.0.0.0", "--server.port=8000"]




