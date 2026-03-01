# Local System Monitor (MCP Server)

A lightweight, local Model Context Protocol (MCP) server that allows AI agents to monitor host system hardware metrics. 

## Overview
This project demonstrates the core concepts of Anthropic's Model Context Protocol. By exposing local Python functions as standardized MCP Tools, any MCP-compatible AI client (like Claude Desktop or Cursor) can autonomously check the host machine's CPU and RAM utilization.

## Tech Stack
* **Python 3**
* **FastMCP:** For rapid MCP server initialization.
* **psutil:** For cross-platform hardware monitoring.

## Available Tools
1. `get_memory_usage`: Returns Total, Available, and Percentage of RAM used.
2. `get_cpu_usage`: Returns current CPU utilization percentage.

## How to Run (Testing via Inspector)
```bash
# Create virtual environment and install dependencies
python -m venv venv
source venv/bin/activate
pip install mcp psutil

# Run the MCP Inspector
npx @modelcontextprotocol/inspector python server.py