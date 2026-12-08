from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ElasticFileSystemEnable(str, Enum):
    """Specifies whether to exclude Elastic File System service from account-level encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


ElasticFileSystemEnableOrStr: TypeAlias = Annotated[
    ElasticFileSystemEnable | str, open_enum_validator(ElasticFileSystemEnable)
]
