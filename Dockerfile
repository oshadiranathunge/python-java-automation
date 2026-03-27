FROM eclipse-temurin:17-jdk-jammy
RUN apt-get update && apt-get install -y python3
WORKDIR /app
COPY . .
RUN javac Engine.java
# Setting a default config value
ENV TEST_TARGET="Production_Cloud_Server"
CMD ["python3", "automator.py"]