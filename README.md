# Docker & Kubernetes Demo Project
Flask + Redis visit-counter app, containerized with Docker and deployed on Kubernetes.

## Run with Docker Compose
    docker compose up --build
    curl http://localhost:5000

## Run on Kubernetes (minikube)
    docker build -t flask-k8s-demo:1.0 .
    minikube image load flask-k8s-demo:1.0
    kubectl apply -f k8s/
    minikube service web --url

See Docker_Kubernetes_Project.pdf for the full guide.
