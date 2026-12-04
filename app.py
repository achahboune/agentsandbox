from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict
import uuid
import subprocess
import json
import os

app = FastAPI(title="AgentSandbox API", version="0.1.0")


@app.get("/health")
def health_check() -> Dict[str, str]:
    """Simple health endpoint."""
    return {"status": "ok"}


class AgentConfig(BaseModel):
    """Configuration for a sandboxed AI agent."""
    image: str = Field(..., description="Docker image containing the agent code")
    command: List[str] = Field(..., description="Command to run inside the container")
    env: Dict[str, str] = Field(default_factory=dict, description="Environment variables")
    volumes: Dict[str, str] = Field(
        default_factory=dict,
        description="Host:container volume mappings for persistent storage",
    )
    network: str = Field(
        default="none", description="Docker network mode (default: isolated)"
    )
    timeout_seconds: int = Field(
        default=30, description="Maximum execution time for the agent"
    )


class AgentRunResult(BaseModel):
    """Result of a sandboxed agent execution."""
    run_id: str
    exit_code: int
    stdout: str
    stderr: str
    timed_out: bool


def _run_container(cfg: AgentConfig, run_id: str) -> AgentRunResult:
    """Execute the Docker container with the given configuration."""
    # Build docker run command
    cmd = [
        "docker",
        "run",
        "--rm",
        "--name",
        f"agentsandbox_{run_id}",
        "--network",
        cfg.network,
    ]

    # Environment variables
    for k, v in cfg.env.items():
        cmd.extend(["-e", f"{k}={v}"])

    # Volume mounts
    for host_path, container_path in cfg.volumes.items():
        # Ensure host path exists
        os.makedirs(host_path, exist_ok=True)
        cmd.extend(["-v", f"{os.path.abspath(host_path)}:{container_path}"])

    # Image and command
    cmd.append(cfg.image)
    cmd.extend(cfg.command)

    try:
        completed = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=cfg.timeout_seconds,
        )
        timed_out = False
    except subprocess.TimeoutExpired as e:
        completed = e
        timed_out = True

    return AgentRunResult(
        run_id=run_id,
        exit_code=getattr(completed, "returncode", -1),
        stdout=getattr(completed, "stdout", ""),
        stderr=getattr(completed, "stderr", ""),
        timed_out=timed_out,
    )


@app.post("/run-agent", response_model=AgentRunResult)
def run_agent(config: AgentConfig) -> AgentRunResult:
    """
    Run an AI agent inside an isolated Docker container.
    Returns the execution result, including stdout, stderr and exit code.
    """
    run_id = str(uuid.uuid4())
    result = _run_container(config, run_id)

    if result.timed_out:
        raise HTTPException(
            status_code=408,
            detail="Agent execution timed out after {} seconds".format(
                config.timeout_seconds
            ),
        )
    return result
