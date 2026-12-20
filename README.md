\# Automated Docker CI/CD Pipeline using GitHub Actions



\[!\[Docker CI/CD Pipeline](https://github.com/niharikagulatiom-ship-it/docker-github-actions-cicd/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/niharikagulatiom-ship-it/docker-github-actions-cicd/actions)

!\[Docker](https://img.shields.io/badge/Docker-Containerization-blue)

!\[Python](https://img.shields.io/badge/Python-3.12-green)

!\[Tests](https://img.shields.io/badge/Tests-4%20Passed-brightgreen)



\## Project Overview



An automated CI/CD pipeline for a containerized Flask Task Manager application using Docker, GitHub Actions and Docker Hub. The pipeline automatically tests, builds, tags and publishes Docker images whenever source code is updated.



\## Technologies Used



\- Docker

\- Docker Compose

\- Git and GitHub

\- GitHub Actions

\- Docker Hub

\- Python Flask

\- pytest

\- HTML and CSS

\- YAML



\## Project Architecture



```mermaid

flowchart TD

&#x20;   A\[Developer] --> B\[Git Push]

&#x20;   B --> C\[GitHub Repository]

&#x20;   C --> D\[GitHub Actions]

&#x20;   D --> E\[Automated pytest Testing]

&#x20;   E --> F\[Docker Image Build]

&#x20;   F --> G\[Docker Hub Registry]

&#x20;   G --> H\[Pull Published Image]

&#x20;   H --> I\[Running Task Manager]

```



\## Key Features



\- Containerized Flask web application.

\- Automated CI/CD workflow triggered by Git pushes.

\- Four automated application tests.

\- Secure credential management using GitHub Secrets.

\- Automated Docker image building and publishing.

\- Image versioning using Git commit SHA.

\- Application health-check endpoint.

\- Optimized Docker build context using .dockerignore.

\- Successful automated application update from Version 1.0 to Version 2.0.



\## CI/CD Pipeline Stages



1\. Checkout source code.

2\. Configure Python environment.

3\. Install application dependencies.

4\. Execute automated tests.

5\. Authenticate with Docker Hub.

6\. Build and tag the Docker image.

7\. Publish the image to Docker Hub.



\## Run the Application



Pull the published image:



```bash

docker pull niharika012/devops-task-manager:latest

```



Run the container:



```bash

docker run -d --name task-manager -p 5000:5000 niharika012/devops-task-manager:latest

```



Access the application at http://localhost:5000



\## Run Using Docker Compose



```bash

docker compose up -d --build

```



\## Automated Testing



```bash

docker compose run --rm web python -m pytest -v

```



All four application tests passed successfully.



\## Project Results



\- Initial configured pipeline completed in 55 seconds.

\- Version 2.0 pipeline completed in approximately 60 seconds.

\- Successfully published Docker images with latest and commit SHA tags.

\- Verified the updated application using the published Docker image.



\## Docker Hub



https://hub.docker.com/r/niharika012/devops-task-manager



\## Application Preview



!\[Task Manager Version 2.0](screenshots/15-version-2-application-working.png)



\## CI/CD Pipeline Execution



!\[Successful Pipeline](screenshots/10-cicd-pipeline-success.png)



\## Screenshots



Detailed project execution screenshots are available in the screenshots directory.



\## Learning Outcomes



Gained practical experience in CI/CD automation, containerization, version control, automated testing, secure credential management and Docker image publishing.



\## Project Limitations



This is an educational project. Tasks are stored in memory, and the application is verified locally using a Flask development server. Automated production server deployment is not included.



\## Author



Niharika Gulati

