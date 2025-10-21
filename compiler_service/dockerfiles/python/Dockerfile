# Use the official Python 3.8 image
FROM python:3.8-slim

# Install build-essential for compiling some Python packages
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install popular Python packages
RUN pip install --no-cache-dir numpy pandas matplotlib scikit-learn scipy requests flask django beautifulsoup4 lxml pillow pytest sympy

# Set the working directory
WORKDIR /usr/src/app

# This command keeps the container running in the background
CMD ["tail", "-f", "/dev/null"]
