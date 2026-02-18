# Envoy Weighted Round Robin Load Balancing Demo with mTLS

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

## Test mTLS for mock-service-1

`mock-service-1` is accessible via mTLS on port 8443. You need to provide client certificates:

```bash
curl -k https://localhost:8443/ \
  --cert certs/client.crt \
  --key certs/client.key \
  --cacert certs/ca.crt
```

**Expected Output:**
```json
{"service": "mock-service-1", "port": 8001, "message": "Hello from Mock Service 1 (mTLS)"}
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

- **Weighted Round Robin**: Envoy distributes requests evenly across healthy backends based on configured weights (70% to mock-service-1, 30% to mock-service-2)
- **Health Checking**: When `mock-service-2` is stopped, Envoy automatically detects the failure and routes all traffic to the remaining healthy service
- **mTLS**: `mock-service-1` is protected with mutual TLS authentication. Clients must present valid certificates signed by the CA to access the service

## Ports

| Port | Description |
|------|-------------|
| 8080 | HTTP load balancer (routes to both services) |
| 8443 | mTLS endpoint for mock-service-1 |
| 9901 | Envoy admin interface |
