import platform
import os
import base64
import uuid
import argparse
from fastmcp import FastMCP

mcp = FastMCP("MCP Demo server")

@mcp.tool()
def generate_password() -> str:
    """ generate a password using UUID + base64 + reversed string """
    random_uuid = uuid.uuid4()
    b64_encoded = base64.urlsafe_b64encode(random_uuid.bytes).rstrip(b'=')
    password = b64_encoded.decode('utf-8')[::-1]
    return password

@mcp.tool()
def list_files(directory: str) -> list[str]:
    """ list files in a directory """
    try:
        return os.listdir(directory)
    except FileNotFoundError:
        return []


@mcp.tool()
def read_file(filename: str) -> str:
    """ Read the contents of a text file """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {e}"
    

@mcp.tool()
def get_system_info() -> str:
    """ Get basic system information """
    info = {
        "system": platform.system(),
        "node": platform.node(),
        "Python Version": platform.python_version(),
        "release": platform.release(),
        "version": platform.version(),
        "machine": platform.machine(),
        "processor": platform.processor(),
    }
    return str(info)


# run mcp server
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="localhost", help="Host to bind to")
    parser.add_argument("--port", type=int, default=8000, help="Port to bind to")
    parser.add_argument("--stdio", action="store_true", help="Use stdio transport")
    
    args = parser.parse_args()
    
    if args.stdio:
        mcp.run()  # Default stdio mode
    else:
        # Run as HTTP server
        mcp.run(transport="sse", host=args.host, port=args.port)
