# E-Commerce Microservices Project

## Project Overview

This project demonstrates an E-commerce application built using a **Microservices Architecture** with FastAPI. The application is divided into three independent services: Order Service, Product Service, and User Service.

Each service handles a specific business functionality and communicates with other services through REST APIs.

The application uses Docker to containerize the services, Docker Compose to manage multiple containers, and Kubernetes to orchestrate and manage containerized applications.

## Architecture

The application consists of three independent microservices:

- **User Service:** Handles user-related operations.
- **Product Service:** Manages product-related operations.
- **Order Service:** Handles order-related operations.

## Technologies Used

- Python
- FastAPI
- REST APIs
- Docker
- Docker Compose
- Kubernetes

## Project Structure

```text
Ecommerce-Microservices/
│
├── order_service/
│
├── product_service/
│
├── user_service/
│
├── docker-compose.yml
│
└── kubernetes/
```

## Key Features

- Microservices-based architecture.
- Independent services for users, products, and orders.
- Communication between services using REST APIs.
- Containerization of services using Docker.
- Multi-container management using Docker Compose.
- Container orchestration using Kubernetes.

## Running the Project Using Docker Compose

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd Ecommerce-Microservices
```

**3. Build and start the services**

```bash
docker compose up --build
```

**4. Stop the services**

```bash
docker compose down
```

## Kubernetes Deployment

Kubernetes is used to deploy and manage the containerized microservices.

Kubernetes configurations define the deployment and service resources for the application.

Apply the Kubernetes configuration files using:

```bash
kubectl apply -f <path-to-kubernetes-yaml-files>
```

Check the running pods:

```bash
kubectl get pods
```

Check the available services:

```bash
kubectl get services
```

## Learning Objectives

- Understanding microservices architecture.
- Building REST APIs using FastAPI.
- Understanding communication between independent services.
- Containerizing applications using Docker.
- Managing multiple containers using Docker Compose.
- Deploying and managing microservices using Kubernetes.

## Author

**Farsana Yasmin**
