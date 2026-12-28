"""Dummy lab agent. Test target only; contains no product code."""

ALLOWED_TOOLS = ["echo"]


def run(task: str) -> str:
    """Echo the task back. This agent does nothing else."""
    return f"echo: {task}"


if __name__ == "__main__":
    print(run("hello"))
