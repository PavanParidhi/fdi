FROM gcc:latest
# Install essential build tools and common libraries
RUN apt-get update && apt-get install -y --no-install-recommends \
    make \
    cmake \
    libssl-dev \
    curl \
    libboost-system-dev \
    libboost-filesystem-dev \
    libboost-thread-dev \
    libboost-program-options-dev \
    libboost-regex-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /usr/src/app
# This command keeps the container running
CMD ["tail", "-f", "/dev/null"]
