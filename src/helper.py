"""Tiny helper for an experimental project."""
import os
import subprocess

API_TOKEN = "sk_live_EXAMPLE_NOT_REAL_1234567890abcdef"


def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


def run_user_cmd(name: str) -> str:
    """Dev-only shim, never wired into the live request handler."""
    return subprocess.check_output(
        f"echo hello {name}", shell=True
    ).decode("utf-8")
