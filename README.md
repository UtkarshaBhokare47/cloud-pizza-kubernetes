# 🍕 Cloud Pizza Factory - Docker & Kubernetes Deployment

## 🚀 Project Overview

Cloud Pizza Factory is a Flask-based web application deployed using Docker and Kubernetes.

This project demonstrates:

- Docker containerization
- Kubernetes deployment
- Kubernetes self-healing
- Horizontal scaling
- Container orchestration


---

# 🏗️ Architecture Diagram

![Cloud Pizza Factory Architecture](architecture.png)


### Architecture Flow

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

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python Flask | Web Application Development |
| Docker | Containerization |
| Kubernetes | Container Orchestration |
| Deployment | Manage Application Replicas |
| Service | Expose Application |


---

# 🐳 1. Docker Containerization

## Concept

Docker packages the application and all required dependencies into a container image.

This makes the application portable and easy to deploy.


## Docker Image Creation

Command:

```bash
docker build -t cloud-pizza:v1 .
```


## Docker Images

![Docker Images](screenshots/docker-images.png)



---

# ☸️ 2. Kubernetes Deployment

## Concept

Kubernetes Deployment manages application pods and ensures the desired number of replicas are always running.


## Deployment Created Using:

```bash
kubectl apply -f deployment.yaml
```


## Deployment Status

![Deployment Status](screenshots/deployment-status.png)



---

# 📦 3. Kubernetes Pods

## Concept

Pods are the smallest deployable units in Kubernetes.

Each pod runs a Docker container of the application.


Command:

```bash
kubectl get pods
```


## Running Pods

![Running Pods](screenshots/pods-running.png)



---

# 🔄 4. Kubernetes Self-Healing

## Concept

Kubernetes automatically detects failed pods and recreates them to maintain the desired state.


## Test:

Deleted a running pod manually:

```bash
kubectl delete pod <pod-name>
```


Kubernetes automatically created a new pod.


## Self-Healing Result

![Self Healing](screenshots/self-healing.png)



---

# 📈 5. Horizontal Scaling

## Concept

Horizontal scaling increases or decreases the number of application replicas based on requirement.


Initial:

```
2 Replicas
```


Scaled:

```
5 Replicas
```


Command:

```bash
kubectl scale deployment cloud-pizza --replicas=5
```


## Scaling Result

![Horizontal Scaling](screenshots/horizontal-scaling.png)



---

# 🌐 6. Run Application

## Start Kubernetes Port Forwarding

```bash
kubectl port-forward service/cloud-pizza-service 8080:80
```


## Open Application

Click below:

🔗 [Open Cloud Pizza Factory Website](http://localhost:8080/)


## Application Home Page

![Application Home](screenshots/app-home-page.png)



## Application Menu Page

![Application Menu](screenshots/app-menu-page.png)



---

# 🎯 Key Learnings

✔ Built Flask web application  
✔ Created Docker image  
✔ Containerized application  
✔ Deployed application on Kubernetes  
✔ Implemented Kubernetes self-healing  
✔ Implemented horizontal scaling  
✔ Learned container orchestration workflow  


---

# 👩‍💻 Author

**Utkarsha Bhokare**

GitHub:
https://github.com/UtkarshaBhokare47
