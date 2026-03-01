from mcp.server.fastmcp import FastMCP
import psutil

# Initialize the local MCP Server
mcp = FastMCP("System Monitor")

@mcp.tool()
def get_memory_usage() -> str:
    """Get the current RAM usage of the local Mac."""
    mem = psutil.virtual_memory()
    total_gb = mem.total / (1024**3)
    available_gb = mem.available / (1024**3)
    
    return f"Total RAM: {total_gb:.2f} GB | Available: {available_gb:.2f} GB | Used: {mem.percent}%"

@mcp.tool()
def get_cpu_usage() -> str:
    """Get the current CPU utilization percentage."""
    # interval=1 tells psutil to monitor the CPU for 1 second to calculate the active load
    cpu_percent = psutil.cpu_percent(interval=1)
    return f"Current CPU Usage: {cpu_percent}%"

if __name__ == "__main__":
    # This tells your local server to listen for standard input/output
    mcp.run()