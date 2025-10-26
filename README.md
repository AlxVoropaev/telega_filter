# Telega Filter

A Docker-based development and production environment with NVIDIA CUDA 12.8 and PyTorch 2.9.

## Requirements

- Docker with NVIDIA Container Toolkit
- Docker Compose
- NVIDIA GPU with CUDA support


## Quick Start

### Using the Python Launcher (Recommended)

The `launch.py` script provides a clean interface for all Docker operations:

```bash
# Build container image
python launch.py build

# Launch development container
python launch.py dev

# Launch production service
python launch.py prod

# Stop containers
python launch.py stop

# Show status
python launch.py status

# Show logs
python launch.py logs
```


## Container Details

- **Base Image**: NVIDIA CUDA 12.8
- **PyTorch Version**: 2.9.0 with CUDA 12.8 support
- **User**: Configurable via environment variables (see `.env` file)
- **Working Directory**: `/workspace`
- **Mounted Volumes**: Current directory, SSH keys, Git config


## Development Workflow

1. Start the container: `python launch.py dev`
2. Access the container: `docker-compose exec telega_filter bash`
3. Develop your code in the mounted `/workspace` directory
4. Install additional dependencies: `pip install package_name`
5. Update `requirements.txt` to persist dependencies

## GPU Support

The container is configured with NVIDIA runtime and has access to all GPU devices. PyTorch will automatically detect and use available CUDA devices.

## File Structure

```
.
├── Dockerfile              # Container definition
├── docker-compose.yml      # Orchestration configuration
├── .dockerignore          # Files to ignore during build
├── requirements.txt       # Python dependencies
├── launch.py              # Python launcher script
└── README.md             # This file
```

## Automatic User Detection

The commands automatically detect your system user information:

- **USER_UID**: Automatically set to your current UID (`id -u`)
- **USER_GID**: Automatically set to your current GID (`id -g`)  
- **USERNAME**: Automatically set to your current username (`whoami`)

No manual configuration required! The environment variables are set inline with the docker-compose commands.
