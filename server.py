from mcp.server.fastmcp import FastMCP
import subprocess


mcp = FastMCP(
    "My Linux MCP Server"
)


@mcp.tool()
def get_server_info():

    hostname=subprocess.check_output(
        ["hostname"]
    ).decode()

    uptime=subprocess.check_output(
        ["uptime"]
    ).decode()

    return {
        "hostname":hostname,
        "uptime":uptime
    }



@mcp.tool()
def check_disk():

    result=subprocess.check_output(
        "df -h",
        shell=True
    )

    return result.decode()



if __name__=="__main__":

    mcp.run(
        transport="streamable-http"
    )
