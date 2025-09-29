FROM python:3.11-slim

# Set work directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY . .

# Run app as current user (optional)
# ARG USER_ID
# ARG GROUP_ID
# RUN groupadd -g $GROUP_ID hostgroup && useradd -m -u $USER_ID -g $GROUP_ID hostuser
# USER hostuser

# Expose port
EXPOSE 8000

# Run uvicorn via the Python module runner. This is more robust inside slim images
# where the uvicorn console script may not be available on $PATH for some setups.
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
# Make sure your requirements.txt includes uvicorn, e.g.: