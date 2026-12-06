FROM python:3.11-slim
ARG FLAG
WORKDIR /app
RUN pip install --no-cache-dir flask requests
COPY app.py /app/app.py
RUN printf '%s' "$FLAG" > /flag.txt
EXPOSE 80
CMD ["python", "/app/app.py"]
