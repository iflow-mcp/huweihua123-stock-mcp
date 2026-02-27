#!/usr/bin/env python3
"""Stdio server entry point for iflow-mcp stock MCP server.

This script provides a stdio-based MCP server that can be used with
AI agents like Claude Desktop, Cursor, etc.
"""

import sys
from src.server.mcp.server import create_mcp_server


def main():
    """Main entry point for stdio MCP server."""
    mcp_server = create_mcp_server()
    mcp_server.run(transport='stdio')


if __name__ == "__main__":
    main()