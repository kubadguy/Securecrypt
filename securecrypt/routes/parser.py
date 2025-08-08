# routes/parser.py
import re

def parse_routes(content):
    """
    Parses the routes file syntax into structured commands.

    Args:
        content (str): Raw file content.

    Returns:
        list[dict]: Parsed route data.
    """
    routes = []
    route_blocks = re.split(r"route\s+\d+\s*:", content, flags=re.IGNORECASE)[1:]

    for block in route_blocks:
        block = block.strip()
        if not block:
            continue

        routes.append({
            "raw": block,
            "lines": [line.strip() for line in block.splitlines() if line.strip()]
        })
    
    return routes
# securecrypt/routes/parser.py
def parse_route(line):
    """
    Parses a single route definition string into a dict.
    Example:
        "GET /hello -> print('hi')"
    """
    try:
        method_path, action = line.split("->", 1)
        method, path = method_path.strip().split(" ", 1)
        return {
            "method": method.strip(),
            "path": path.strip(),
            "action": action.strip()
        }
    except ValueError:
        raise ValueError(f"Invalid route format: {line}")
