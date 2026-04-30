FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy and install dependencies first (cache trick)
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy app code
COPY . .

# Expose port
EXPOSE 5000

# Start the app
CMD ["python", "app.py"]
