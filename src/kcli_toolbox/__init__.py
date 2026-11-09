from .config import version, PROJECT_NAME, COMMAND_NAME

__all__ = ["version", "PROJECT_NAME", "COMMAND_NAME"]

def main() -> None:
    print(f"{PROJECT_NAME} {version}")