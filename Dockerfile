# Use official Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your code
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Start FastAPI app (adjust main:app if your entrypoint is different)
CMD ["uvicorn", "rain_prediction.main:app", "--host", "0.0.0.0", "--port", "8000"]