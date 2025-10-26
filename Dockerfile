# Use NVIDIA CUDA 12.8 as base image
FROM nvidia/cuda:12.8.1-cudnn-devel-ubuntu22.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV CUDA_HOME=/usr/local/cuda
ENV PATH=${CUDA_HOME}/bin:${PATH}
ENV LD_LIBRARY_PATH=${CUDA_HOME}/lib64:${LD_LIBRARY_PATH}

# Install system dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    python-is-python3 \
    build-essential \
    git \
    wget \
    curl \
    vim \
    htop \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip
RUN python -m pip install --upgrade pip

# Create user with matching UID/GID from environment variables
ARG USER_UID=1000
ARG USER_GID=1000
ENV USERNAME=user

RUN groupadd -g ${USER_GID} ${USERNAME} && \
    useradd -u ${USER_UID} -g ${USER_GID} -m -s /bin/bash ${USERNAME}

# Set working directory
WORKDIR /workspace

# Install PyTorch 2.9 with CUDA support
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install torch==2.9.0 torchvision --index-url https://download.pytorch.org/whl/cu128

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Change ownership to the user
RUN chown -R ${USERNAME}:${USERNAME} /workspace

# Switch to the user
USER ${USERNAME}

# Default command
CMD ["/bin/bash"]
