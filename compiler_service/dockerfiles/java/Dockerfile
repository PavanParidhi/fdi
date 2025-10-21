FROM openjdk:11-jdk

# Install Maven for dependency management and common utilities
RUN apt-get update && apt-get install -y maven && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/src/app
# This command keeps the container running
CMD ["tail", "-f", "/dev/null"]