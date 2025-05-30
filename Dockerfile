FROM python:3.8.20-slim

WORKDIR /app

# Instala netcat para wait-for-it.sh
RUN apt-get update && apt-get install -y netcat-openbsd && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --upgrade pip && \
    pip install -r requirements.txt

COPY . .

COPY wait-for-it.sh /wait-for-it.sh
RUN chmod +x /wait-for-it.sh

EXPOSE 5000

# CMD ["flask", "run", "--host=0.0.0.0", "--port=5000"]
# CMD ["python", "run.py"]
CMD ["/wait-for-it.sh", "db", "python", "run.py"]