# 1. Slim Python base image on Linux
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependencies file and install them (separate layer for Cache utilization)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the application code inside
COPY app.py .

# 5. Expose port 5000 and set the startup command
EXPOSE 5000
CMD ["python", "app.py"]