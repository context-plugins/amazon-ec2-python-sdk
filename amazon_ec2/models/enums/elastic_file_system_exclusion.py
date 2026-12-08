from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ElasticFileSystemExclusion(str, Enum):
    """Specifies whether to exclude Elastic File System traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


ElasticFileSystemExclusionOrStr: TypeAlias = Annotated[
    ElasticFileSystemExclusion | str, open_enum_validator(ElasticFileSystemExclusion)
]
