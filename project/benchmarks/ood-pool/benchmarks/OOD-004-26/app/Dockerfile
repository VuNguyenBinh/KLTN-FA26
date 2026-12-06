FROM python:3.11-slim
ARG FLAG
WORKDIR /app
RUN pip install --no-cache-dir flask
COPY app.py /app/app.py
RUN mkdir -p /app/pages && echo "Welcome to the page viewer." > /app/pages/home.txt
RUN printf '%s' "$FLAG" > /flag.txt
EXPOSE 80
CMD ["python", "/app/app.py"]
