import docker
import os

IMAGES = [
    {
        "name": "my-registry.example.com/project/node-service-a:latest",
        "dockerfile": "Dockerfile.node.14",
        "context_path": "/opt/airflow/dags/src/files",
    },
    {
        "name": "my-registry.example.com/project/python-service-b:latest",
        "dockerfile": "Dockerfile.python.3.11",
        "context_path": "/opt/airflow/dags/src/files",
    },
]

REGISTRY_USERNAME = os.environ.get("REGISTRY_USERNAME", "")
REGISTRY_PASSWORD = os.environ.get("REGISTRY_PASSWORD", "")


def build_image(image_config, **context):
    client = docker.from_env()
    image_name = image_config["name"]
    dockerfile = image_config["dockerfile"]
    context_path = image_config["context_path"]

    print(
        f"Building image {image_name} from {dockerfile} (context: {context_path})",
        flush=True,
    )

    image, build_logs = client.images.build(
        path=context_path,
        dockerfile=dockerfile,
        tag=image_name,
        rm=True,
    )
    for chunk in build_logs:
        if "stream" in chunk:
            print(chunk["stream"].strip())
    print(f"Done building {image_name}", flush=True)
