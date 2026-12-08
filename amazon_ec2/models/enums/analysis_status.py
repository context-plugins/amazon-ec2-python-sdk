from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisStatus(str, Enum):
    """The status of Network Access Scope Analysis."""

    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    __str__ = str.__str__


AnalysisStatusOrStr: TypeAlias = Annotated[AnalysisStatus | str, open_enum_validator(AnalysisStatus)]
