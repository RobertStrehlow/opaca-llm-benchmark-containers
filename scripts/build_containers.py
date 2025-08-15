import os
import subprocess

# Configuration for each container
containers_config = {
    "music_platform": [
        {"class": "MusicPlayerAgent", "name": "MusicPlayerAgent"},
        {"class": "PlaylistAgent", "name": "PlaylistAgent"},
        {"class": "SocialAgent", "name": "SocialAgent"},
    ],
    "smart_office": [
        {"class": "DeskBookingAgent", "name": "DeskBookingAgent"},
        {"class": "DiagnosticsAgent", "name": "DiagnosticsAgent"},
        {"class": "KitchenAgent", "name": "KitchenAgent"},
        {"class": "LightControlAgent", "name": "LightControlAgent"},
        {"class": "RoomAgent", "name": "RoomAgent"},
        {"class": "SensorAgent", "name": "SensorAgent"},
    ],
    "warehouse": [
        {"class": "CustomerAgent", "name": "CustomerAgent"},
        {"class": "LogisticsRobotAgent", "name": "LogisticsRobotAgent1", "args": {"loc": "zone-A"}},
        {"class": "LogisticsRobotAgent", "name": "LogisticsRobotAgent2", "args": {"loc": "zone-C"}},
        {"class": "LogisticsRobotAgent", "name": "LogisticsRobotAgent3", "args": {"loc": "zone-D"}},
        {"class": "ManagerAgent", "name": "ManagerAgent"},
        {"class": "WarehouseAgent", "name": "WarehouseAgent"},
    ],
}

BASE_DIR = "src"

# A template for the main.py file
APP_TEMPLATE = '''
import opaca
from opaca import Container, create_routes
from agents import {agents_list}

container = Container("resources/{container_name}.json")

{agents_init}

if __name__ == "__main__":
    opaca.run(container, "{container_name}")
'''


def create_container_dir(name, agents):
    """Creates a directory for the given container and its agents."""
    dir_path = os.path.join(BASE_DIR)

    # Create main.py
    agents_list = ", ".join(f'{agent["class"]}' for agent in agents)

    agent_init = "\n".join(
        f'agent{i} = {agent["class"]}(container=container, agent_id="{agent["name"]}",' + (", ".join(f'{k}={repr(v)}' for k, v in agent.get("args", {}).items())) +
        f')' for i, agent in enumerate(agents)
    )

    with open(os.path.join(dir_path, "main.py"), "w") as f:
        f.write(APP_TEMPLATE.format(
            agents_list=agents_list,
            agents_init=agent_init,
            container_name=name
        ))

def build_container(name):
    dir_path = os.path.join(BASE_DIR)
    tag = f"{name.lower().replace('_', '-')}"
    subprocess.run(["docker", "build", "-t", tag, "."], cwd=dir_path, check=True)

def main():
    os.makedirs(BASE_DIR, exist_ok=True)
    for container, agents in containers_config.items():
        print(f"Creating container: {container}")
        create_container_dir(container, agents)
        build_container(container)

if __name__ == "__main__":
    main()
