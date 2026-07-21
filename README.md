# my-mcp-server
my-mcp-server = 自定义 MCP Server 项目名（Model Context Protocol，模型上下文协议，Anthropic 推出） 简单理解：让 Claude / Cursor / Cline 等 AI 调用你自己写的工具、访问本地文件、内网接口、数据库的服务程序。
# My MCP Server

基于 Model Context Protocol (MCP) 构建的 Linux 智能运维服务。

通过 MCP 协议将服务器管理能力开放给 AI Agent，实现：

- Linux服务器信息查询
- 磁盘空间检查
- Docker管理
- 系统监控
- 自动化运维


## 技术栈

- Python 3.10+
- FastMCP
- MCP Protocol
- Ubuntu 24.04
- Systemd
- Uvicorn
- Streamable HTTP


## 项目架构
             AI Client
        (Claude/Cursor)

                |
                |
           MCP Protocol

                |

        FastMCP Server

                |

        Linux Server

        |       |       |
      CPU    Disk    Docker


