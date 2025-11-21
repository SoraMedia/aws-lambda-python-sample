#!/bin/sh

echo "START Install"

sudo chown -R vscode:vscode .

uv venv --allow-existing
uv sync

uv pip compile pyproject.toml -o requirements.txt

echo "END Install"