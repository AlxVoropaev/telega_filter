#!/usr/bin/env python3
"""
Docker container launcher for telega_filter project.
Provides commands to build, launch dev, and launch production containers.
"""

import os
import subprocess
import sys
from pathlib import Path

import click


def get_user_info():
    """Get current user UID and GID."""
    try:
        uid = os.getuid()
        gid = os.getgid()
        return uid, gid
    except AttributeError:
        # Fallback for Windows or systems without getuid/getgid
        return 1000, 1000


def run_command(cmd, check=True, capture_output=False):
    """Run a shell command and return the result."""
    click.echo(f"Running: {' '.join(cmd)}")
    
    try:
        result = subprocess.run(
            cmd, 
            check=check, 
            capture_output=capture_output,
            text=True
        )
        return result
    except subprocess.CalledProcessError as e:
        click.echo(f"Error running command: {e}", err=True)
        sys.exit(1)


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Docker container launcher for telega_filter project."""
    pass


@cli.command()
@click.option('--no-cache', is_flag=True, help='Build without using cache')
def build(no_cache):
    """Build the Docker container image."""
    click.echo("🔨 Building Docker container image...")
    
    uid, gid = get_user_info()
    click.echo(f"Using UID: {uid}, GID: {gid}, Username: user (fixed)")
    
    # Set environment variables
    env = os.environ.copy()
    env.update({
        'USER_UID': str(uid),
        'USER_GID': str(gid)
    })
    
    # Build command
    cmd = ['docker', 'compose', 'build']
    if no_cache:
        cmd.append('--no-cache')
    
    # Run build
    result = subprocess.run(cmd, env=env, check=True)
    
    if result.returncode == 0:
        click.echo("✅ Container image built successfully!")
    else:
        click.echo("❌ Build failed!", err=True)
        sys.exit(1)


@cli.command()
@click.option('--detach', '-d', is_flag=True, default=True, help='Run in detached mode')
@click.option('--rebuild', is_flag=True, help='Rebuild before launching')
def dev(detach, rebuild):
    """Launch development container."""
    click.echo("🚀 Launching development container...")
    
    uid, gid = get_user_info()
    click.echo(f"Using UID: {uid}, GID: {gid}, Username: user (fixed)")
    
    # Set environment variables
    env = os.environ.copy()
    env.update({
        'USER_UID': str(uid),
        'USER_GID': str(gid)
    })
    
    # Build command
    cmd = ['docker', 'compose', 'up']
    if detach:
        cmd.append('-d')
    if rebuild:
        cmd.append('--build')
    
    # Run command
    result = subprocess.run(cmd, env=env, check=True)
    
    if result.returncode == 0:
        click.echo("✅ Development container launched successfully!")
        click.echo("Access with: docker compose exec telega_filter bash")
    else:
        click.echo("❌ Failed to launch development container!", err=True)
        sys.exit(1)


@cli.command()
@click.option('--rebuild', is_flag=True, help='Rebuild before launching')
def prod(rebuild):
    """Launch production service."""
    click.echo("🚀 Launching production service...")
    
    uid, gid = get_user_info()
    click.echo(f"Using UID: {uid}, GID: {gid}, Username: user (fixed)")
    
    # Set environment variables
    env = os.environ.copy()
    env.update({
        'USER_UID': str(uid),
        'USER_GID': str(gid)
    })
    
    # Build command
    cmd = ['docker', 'compose', 'up']
    if rebuild:
        cmd.append('--build')
    
    # Run command
    result = subprocess.run(cmd, env=env, check=True)
    
    if result.returncode == 0:
        click.echo("✅ Production service launched successfully!")
    else:
        click.echo("❌ Failed to launch production service!", err=True)
        sys.exit(1)


@cli.command()
def stop():
    """Stop all containers."""
    click.echo("🛑 Stopping containers...")
    
    result = subprocess.run(['docker', 'compose', 'down'], check=True)
    
    if result.returncode == 0:
        click.echo("✅ Containers stopped successfully!")
    else:
        click.echo("❌ Failed to stop containers!", err=True)
        sys.exit(1)


@cli.command()
def status():
    """Show container status."""
    click.echo("📊 Container status:")
    
    result = subprocess.run(['docker', 'compose', 'ps'], check=True)
    
    if result.returncode != 0:
        click.echo("❌ Failed to get container status!", err=True)
        sys.exit(1)


@cli.command()
def logs():
    """Show container logs."""
    click.echo("📋 Container logs:")
    
    result = subprocess.run(['docker', 'compose', 'logs', '-f'], check=True)
    
    if result.returncode != 0:
        click.echo("❌ Failed to get container logs!", err=True)
        sys.exit(1)


if __name__ == '__main__':
    cli()
