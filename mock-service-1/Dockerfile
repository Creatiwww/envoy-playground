FROM python:3.11-slim

WORKDIR /app

COPY mock-service-1/server.py .
COPY certs/ca.crt /certs/
COPY certs/server.crt /certs/
COPY certs/server.key /certs/

EXPOSE 8001

CMD ["python", "server.py", "8001"]
