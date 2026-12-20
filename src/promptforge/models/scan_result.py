from dataclasses import dataclass

from .project_file import ProjectFile
from .project_directory import ProjectDirectory


@dataclass(slots=True)
class ScanResult:
    root: ProjectDirectory
    directories: list[ProjectDirectory]
    files: list[ProjectFile]