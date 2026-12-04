# ai agent sandbox

AgentSandbox is a local **ai agent sandbox** that lets you run autonomous AI agents safely on your machine. With pre‑configured containers, network isolation, and persistent storage, developers can test and iterate on AI agents without worrying about security or complex setup.

## Problem

Developing and testing autonomous AI agents often requires a secure, isolated environment. Without proper isolation, agents can unintentionally access external networks, corrupt data, or interfere with other services. Existing tools either lack network isolation, require extensive manual configuration, or are too heavyweight for small teams and startups.

## Solution

AgentSandbox provides a ready‑to‑use **local ai sandbox** built on Docker. Each agent runs in its own container with:

- Full network isolation to prevent unwanted outbound traffic  
- Persistent storage that survives container restarts  
- Simple lifecycle commands for building, running, and cleaning up environments  

All of this is delivered at a price point that fits indie developers and early‑stage AI startups.

## Who is it for

- AI developers building autonomous agents  
- Startups prototyping AI‑driven products  
- Researchers needing a secure offline environment for AI experiments  
- Teams that want a developer‑friendly AI development environment without managing complex infrastructure  

## Features

- **Container isolation**: Each agent runs in a Docker container with its own network namespace.  
- **Persistent storage**: Volumes are automatically attached, ensuring data survives restarts.  
- **One‑click setup**: Install dependencies and launch the sandbox with three commands.  
- **API health check**: `/health` endpoint confirms the sandbox is running.  
- **Demo endpoint**: A sample `/demo` route shows how agents can be invoked.  
- **Configurable resources**: Adjust CPU and memory limits per container.  
- **Logging & monitoring**: Built‑in logs are accessible via Docker logs.  

## Use cases

- **Secure AI testing** – Validate an agent’s behavior without exposing it to the internet.  
- **Offline AI agents** – Run agents in environments with no external connectivity.  
- **Rapid prototyping** – Spin up a new sandbox for each feature branch and discard it after testing.  
- **Educational labs** – Teach AI safety concepts using isolated containers.  

## Installation and configuration

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

For Docker users:

```bash
docker build -t app .
docker run -p 8000:8000 app
```

The API will be available at `http://localhost:8000`. The `/health` endpoint returns `{"status":"ok"}` and the demo endpoint (`/demo`) returns a simple JSON payload to verify the sandbox is operational.

## Usage examples

```bash
# Check sandbox health
curl http://localhost:8000/health
# => {"status":"ok"}

# Call the demo endpoint
curl http://localhost:8000/demo
# => {"message":"AgentSandbox demo response"}
```

To run a custom AI agent, place your agent code in the `agents/` directory, update the Dockerfile if additional dependencies are needed, rebuild the image, and restart the container. The sandbox will automatically mount the `agents/` folder as persistent storage.

## Limitations

- The sandbox relies on Docker; environments without Docker support cannot use it.  
- Network isolation is limited to container‑level rules; advanced firewall configurations must be added manually.  
- Persistent storage is scoped to the local machine; sharing data across multiple hosts requires external volume solutions.  

## Next steps

- Add a web UI for managing multiple agents from a single dashboard.  
- Provide templates for common AI agent frameworks (e.g., LangChain, AutoGPT).  
- Integrate optional monitoring plugins for deeper performance insights.
