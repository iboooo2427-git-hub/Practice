#!/bin/bash

set -e

echo "Building docker container"
docker build -t my-fastapi-app .

echo "Removing previous container if it exists"
docker rm fastapi-container || true

echo "Starting new container"
docker run -d -p 8000:8000 --name fastapi-container my-fastapi-app

echo "Done! App is running at http://localhost:8000"
