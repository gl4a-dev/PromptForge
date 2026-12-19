from pathlib import Path

from promptforge.models.project_file import ProjectFile
from promptforge.models.project_directory import ProjectDirectory
from promptforge.models.scan_result import ScanResult


class Scanner:

    def scan(self, root: Path) -> ScanResult:
        root = root.resolve()

        root_directory = ProjectDirectory(root)
        directories: list[ProjectDirectory] = []
        files: list[ProjectFile] = []

        for path in root.rglob("*"):
            if path.is_dir():
                directories.append(ProjectDirectory(path))

            elif path.is_file():
                files.append(ProjectFile(path))

        return ScanResult(
            root=root_directory,
            directories=directories,
            files=files,
        )