# Envoy Weighted Round Robin Load Balancing Demo

## Build and Start Services

```bash
docker-compose up --build
```

## Verify Weighted Round Robin Load Balancing

Run 6 requests to see the load balancing in action:

```bash
for i in {1..6}; do curl -s http://localhost:8080; echo ""; done
```

**Expected Output:**
```json
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-2", "port": 8002, "message": "Hello from Mock Service 2"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
```

## Simulate Service Failure

Stop `mock-service-2` to demonstrate Envoy's health checking and automatic failover:

```bash
docker-compose stop mock-service-2
```

**Output After Service Removal:**
```json
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1"}
```

## Explanation

- **Weighted Round Robin**: Envoy distributes requests evenly across healthy backends based on configured weights
- **Health Checking**: When `mock-service-2` is stopped, Envoy automatically detects the failure and routes all traffic to the remaining healthy service