from pathlib import Path
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class ProjectFileMapInput(BaseModel):
    """Input schema for ProjectFileMapTool."""
    relative_path: str = Field(
        default=".",
        description="Relative path from project root to inspect.",
    )
    max_items: int = Field(
        default=50,
        description="Maximum number of files to include in the result.",
    )


class ProjectFileMapTool(BaseTool):
    name: str = "project_file_map"
    description: str = (
        "List project files from a relative path to help planning and QA tasks."
    )
    args_schema: Type[BaseModel] = ProjectFileMapInput

    def _run(self, relative_path: str = ".", max_items: int = 50) -> str:
        project_root = Path(__file__).resolve().parents[3]
        target = (project_root / relative_path).resolve()

        if not target.exists():
            return f"Path does not exist: {relative_path}"

        if target.is_file():
            return str(target.relative_to(project_root))

        files = [
            str(path.relative_to(project_root))
            for path in target.rglob("*")
            if path.is_file() and ".venv" not in path.parts
        ]
        files.sort()
        return "\n".join(files[: max(1, max_items)])
