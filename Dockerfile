FROM ubuntu:24.04

# Avoid interactive prompts during package installation
ENV DEBIAN_FRONTEND=noninteractive

# Install Python and pip
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-venv \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy project files
COPY requirements.txt .
COPY pyproject.toml .
COPY minimal/ ./minimal/
COPY system_prompt.txt .

# Create virtual environment and install dependencies
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
ENV MINIMAL_VERBOSE=1

RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir -e .

# Set the entrypoint
CMD ["minimal"]
