from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExportFilesStatus(str, Enum):
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    PENDING = "PENDING"

    __str__ = str.__str__


ExportFilesStatusOrStr: TypeAlias = Annotated[ExportFilesStatus | str, open_enum_validator(ExportFilesStatus)]
