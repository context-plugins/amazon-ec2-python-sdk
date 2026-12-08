from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ElasticGpuState(str, Enum):
    """The state of the Elastic Graphics accelerator."""

    ATTACHED = "ATTACHED"

    __str__ = str.__str__


ElasticGpuStateOrStr: TypeAlias = Annotated[ElasticGpuState | str, open_enum_validator(ElasticGpuState)]
