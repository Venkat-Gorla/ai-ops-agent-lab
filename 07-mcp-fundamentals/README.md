# Lab 07 — MCP Fundamentals

## Overview

Hands-on introduction to Model Context Protocol (MCP), exploring client-server communication, tool discovery, and invocation using Python.

## Architecture

```
             MCP Client
                 |
                 |  Discover Tools
                 |  Invoke Tool
                 |
           MCP Protocol
          (JSON-RPC / STDIO)
                 |
                 v
             MCP Server
                 |
                 v
          Python Tool Function
                 |
                 v
           Tool Response
                 |
                 v
             MCP Client
```

## Success Criteria

| Check                                   | Status |
| --------------------------------------- | :----: |
| Client-server communication using STDIO |   ⬜   |
| Tool discovery and schema inspection    |   ⬜   |
| Tool invocation and response handling   |   ⬜   |
