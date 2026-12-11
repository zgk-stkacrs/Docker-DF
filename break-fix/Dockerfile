# Dockerfile: the recipe Docker follows to build the pipeline image.

# 1. Start from a base image that already has Python 3.12 installed (the slim variant)
FROM python:3.12-slim

# 2. Set the working folder inside the image to /app
WORKDIR /app

# 3. Copy requirements.txt into the image on its own first
COPY requirements.txt .

# 4. Install the packages listed in requirements.txt (add --no-cache-dir)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the pipeline code into the image
COPY pipeline.py .

# 6. Set the command that runs when a container starts from this image
CMD ["python", "pipeline.py"]
