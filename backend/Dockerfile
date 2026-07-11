# Use Python image

FROM python:3.12-slim

# Working directory inside container

WORKDIR /app

# Copy requirements

COPY requirements.txt .

# Install dependencies

RUN pip install --no-cache-dir -r requirements.txt

# Copy project

COPY . .

# Expose Flask port

EXPOSE 5000

# Start Flask

CMD ["python", "app.py"]