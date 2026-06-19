# 🍕 Cloud Pizza Factory - Kubernetes Deployment

## 🚀 Project Overview

Cloud Pizza Factory is a Flask-based web application deployed using Docker and Kubernetes.

The main objective of this project is to demonstrate containerization, Kubernetes deployment, self-healing capability, and horizontal scaling of a web application.

---

# 🏗️ Architecture Diagram

![Cloud Pizza Factory Architecture](architecture.png)

---

# 🛠️ Technologies Used

- Python Flask
- Docker
- Kubernetes
- Kubernetes Deployment
- Kubernetes Service
- Docker Desktop Kubernetes

---

# 🏗️ Project Architecture Flow

```
User Browser
      |
      ↓
localhost:8080
      |
      ↓
Kubernetes Service
      |
      ↓
Kubernetes Deployment
      |
      ↓
Docker Container
      |
      ↓
Flask Application
```

---

# ⚙️ Implementation Steps

## 1. Flask Application Development

Created a web application using Python Flask.

The application provides a Cloud Pizza Factory interface where users can view pizza options.

---

# 🐳 Docker Containerization

The Flask application was containerized using Docker.

### Create Docker Image

```bash
docker build -t cloud-pizza:v1 .
```

### Check Docker Images

```bash
docker images
```

Docker image versions created:

- cloud-pizza:v1
- cloud-pizza:v2
- cloud-pizza:v3

---

# ☸️ Kubernetes Deployment

The Docker container was deployed on a Kubernetes cluster using Deployment.

### Deploy Application

```bash
kubectl apply -f deployment.yaml
```

### Check Deployment Status

```bash
kubectl get deployments
```

### Check Running Pods

```bash
kubectl get pods
```

---

# 🔄 Kubernetes Self-Healing

Kubernetes automatically maintains the desired number of application replicas.

A running pod was manually deleted to test self-healing.

Command used:

```bash
kubectl delete pod <pod-name>
```

After deleting the pod, Kubernetes automatically created a new pod.

Verify:

```bash
kubectl get pods
```

### Result:

- Failed pod was removed
- New pod was automatically recreated
- Application continued running without interruption

---

# 📈 Horizontal Scaling

The application was scaled by increasing replicas.

Initial replicas:

```
2 Pods
```

Scaled replicas:

```
5 Pods
```

Command used:

```bash
kubectl scale deployment cloud-pizza --replicas=5
```

Verify:

```bash
kubectl get pods
```

---

# 🌐 Access Application Locally

The application can be accessed locally using Kubernetes port forwarding.

Start port forwarding:

```bash
kubectl port-forward service/cloud-pizza-service 8080:80
```

Open browser:

```
http://localhost:8080/
```

---

# 📸 Project Screenshots

## Docker Images

![Docker Images](screenshots/docker-images.png)

---

## Kubernetes Deployment Status

![Deployment Status](screenshots/deployment-status.png)

---

## Running Pods

![Running Pods](screenshots/pods-running.png)

---

## Kubernetes Self-Healing

![Self Healing](screenshots/self-healing.png)

---

## Horizontal Scaling

![Horizontal Scaling](screenshots/horizontal-scaling.png)

---

## Application Home Page

![Application Home](screenshots/app-home-page.png)

---

## Application Menu Page

![Application Menu](screenshots/app-menu-page.png)

---

# 🎯 Project Outcomes

✔ Flask application developed using Python  
✔ Application containerized using Docker  
✔ Docker image created successfully  
✔ Kubernetes Deployment implemented  
✔ Multiple replicas managed using Kubernetes  
✔ Self-healing capability demonstrated  
✔ Horizontal scaling implemented from 2 to 5 replicas  
✔ Cloud-native deployment workflow understood  

---

# 👩‍💻 Author

**Utkarsha Bhokare**

GitHub:
https://github.com/UtkarshaBhokore47

---

⭐ If you find this project interesting, feel free to explore the repository.