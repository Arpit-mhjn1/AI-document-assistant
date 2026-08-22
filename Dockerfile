FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip

RUN pip install --no-cache-dir \
    torch==2.4.1 \
    --index-url https://download.pytorch.org/whl/cpu

RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY frontend ./frontend

# Copy only source documents, NOT the ChromaDB database
COPY data/*.txt ./data/
COPY data/*.pdf ./data/

EXPOSE 8000

CMD ["sh", "-c", "python -m src.index_documents && uvicorn src.api:app --host 0.0.0.0 --port 8000"]

