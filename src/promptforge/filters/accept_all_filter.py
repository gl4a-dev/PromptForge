from promptforge.filters.filter import Filter
from promptforge.models import ProjectFile, ProjectDirectory


class AcceptAllFilter(Filter):

    def accept_file(self, file: ProjectFile) -> bool:
        return True

    def accept_directory(self, directory: ProjectDirectory) -> bool:
        return True