# OPACA-LLM Benchmark Containers

This repository contains the source code for OPACA Agent Containers, providing actions for benchmark usage. All actions defined within these containers return deterministic mock data.

## Containers & Agents

### Overview

These are the implemented containers and their agents:

| Container          | Agents                                                                                      | Description                                                                                                            |
|:-------------------|:--------------------------------------------------------------------------------------------|:-----------------------------------------------------------------------------------------------------------------------|
| music-platform     | MusicPlayerAgent, PlaylistAgent, SocialAgent                                                | Simulates a music player, provides Music Playlist management and basic social action features.                         |
| smart-office       | DeskBookingAgent, DiagnosticsAgent, KitchenAgent, LightControlAgent, RoomAgent, SensorAgent | Various services related to a smart-office including booking, diagnostics, smart-spaces and sensor data retrieval.     |
| warehouse          | CustomerAgent, LogisticsRobotAgent, ManagerAgent, WarehouseAgent                            | Functions surrounding a warehouse management and a simple ordering system. The logistic robot is deployed three times. |

### Benchmark Usage

All containers are compatible with the benchmark tests of the [OPACA-LLM](https://github.com/GT-ARC/opaca-llm-ui) project. All implemented actions will have a deterministic execution time. CRUD operations will have a permanent effect on the data during the lifecycle of the container. No external API calls are performed.

## Deployment

### Start the OPACA Platform

First, you need to deploy an OPACA Platform.

#### Manual Deployment

Follow the deployment-guide on the OPACA GitHub repository: https://github.com/GT-ARC/opaca-core?tab=readme-ov-file#getting-started--quick-testing-guide

#### Docker Deployment

Alternatively, you can start the docker image of an OPACA Platform directly from the command line. Make sure to replace `<YOUR_LOCAL_IP>` with your local IP address. You can find it by calling `ipconfig` on Windows or `ifconfig` on Linux.

`docker run -p 8000:8000 -v /var/run/docker.sock:/var/run/docker.sock -e PUBLIC_URL=http://<YOUR_LOCAL_IP>:8000 -e PLATFORM_ENVIRONMENT=DOCKER ghcr.io/gt-arc/opaca/opaca-platform:0.2`

### Build the Containers

To build the containers, you can use the provided script to automate the process.

`python .\scripts\build_containers.py`

### Deploy the Containers

Once built, you can deploy the containers to a running OPACA Platform, by calling the `POST /containers` endpoint of the OPACA Platform. For easier access, you can call this endpoint with the integrated Swagger UI found at `http://<YOUR_LOCAL_IP>:8000/swagger-ui/index.html`.

## DockerHub Repository

All containers are also available on DockerHub:

- Smart Office: https://hub.docker.com/repository/docker/rkader2811/smart-office
- Music Platform: https://hub.docker.com/repository/docker/rkader2811/music-platform
- Warehouse: https://hub.docker.com/repository/docker/rkader2811/warehouse