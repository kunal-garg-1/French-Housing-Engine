# 1. Start with a lightweight version of Python 3.11
FROM python:3.11-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy the requirements file and install the libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the rest of the app's code and models into the container
COPY . .

# 5. Expose port 8000 so the internet can talk to the API
EXPOSE 8000

# 6. The command to start the engine when the container turns on
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]