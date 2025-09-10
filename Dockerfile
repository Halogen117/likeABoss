FROM python:3.12-slim

# Install system dependencies including PortAudio for PyAudio
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    g++ \
    portaudio19-dev \
    python3-dev \
    git \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy README.md first (needed for pyproject.toml)
COPY README.md ./

# Copy only pyproject.toml next
COPY pyproject.toml ./

# Copy source code
COPY src ./src/

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install hatchling && \
    pip install --no-cache-dir -r requirements.txt && \
    # Install the package in development mode using pyproject.toml
    pip install --no-cache-dir -e .

# Copy the rest of the application
COPY . .

# Set default AWS region (will be overridden by .env if provided)
ENV AWS_DEFAULT_REGION=ap-southeast-1

# Command to run when container starts
CMD ["python", "src/augen/app/app.py"]

# Expose the correct port
EXPOSE 8050