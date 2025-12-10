# Apache Aifrlow 3.13 Docker Compose Installation

```bash
docker compose up -d --build
```

## Apache Airflow Microservices

```
eb01687f2c36   apache-airflow-example-worker          "/usr/bin/dumb-init …"   7 seconds ago   Up 4 seconds   8080/tcp                 worker
1e6f4e4ab848   apache-airflow-example-scheduler       "/usr/bin/dumb-init …"   7 seconds ago   Up 4 seconds   8080/tcp                 scheduler
25a23ba16643   apache-airflow-example-dag-processor   "/usr/bin/dumb-init …"   7 seconds ago   Up 4 seconds   8080/tcp                 dag-processor
2c7bd3c033d9   apache-airflow-example-webserver       "/usr/bin/dumb-init …"   7 seconds ago   Up 4 seconds   0.0.0.0:9090->8080/tcp   webserver
84343968e579   apache-airflow-example-initdb          "/bin/bash -c 'airfl…"   7 seconds ago   Up 5 seconds   8080/tcp                 initdb
e656754ac30b   postgres:17.7                          "docker-entrypoint.s…"   7 seconds ago   Up 5 seconds   0.0.0.0:5432->5432/tcp   postgres
a6158bf96f94   redis:8.4.0                            "docker-entrypoint.s…"   7 seconds ago   Up 5 seconds   0.0.0.0:6379->6379/tcp   redis
```