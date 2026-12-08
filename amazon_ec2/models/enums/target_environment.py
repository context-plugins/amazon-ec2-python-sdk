from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetEnvironment(str, Enum):
    """The target virtualization environment."""

    CITRIX = "citrix"
    VMWARE = "vmware"
    MICROSOFT = "microsoft"

    __str__ = str.__str__


TargetEnvironmentOrStr: TypeAlias = Annotated[TargetEnvironment | str, open_enum_validator(TargetEnvironment)]
