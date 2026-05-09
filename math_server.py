from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math Server")


@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Add two numbers and return the result.
    Use this tool when you need to perform addition.
    Arguments:
        a (float): first number
        b (float): second number
    """
    result = a + b
    print(f"[math_server] add({a}, {b}) = {result}")
    return result


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers and return the result.
    Use this tool when you need multiplication.
    Arguments:
        a (float): first number
        b (float): second number
    """
    result = a * b
    print(f"[math_server] multiply({a}, {b}) = {result}")
    return result


if __name__ == "__main__":
    mcp.run(transport="stdio")