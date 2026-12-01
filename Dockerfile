FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY model.pkl inference.py ./
RUN mkdir -p /input/data /output

CMD ["python", "inference.py"]
