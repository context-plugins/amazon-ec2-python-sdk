from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ElasticFileSystem(str, Enum):
    """The exclusion configuration for Elastic File System service."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


ElasticFileSystemOrStr: TypeAlias = Annotated[ElasticFileSystem | str, open_enum_validator(ElasticFileSystem)]
