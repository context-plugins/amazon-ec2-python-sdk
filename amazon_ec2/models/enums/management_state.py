from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagementState(str, Enum):
    """The management state of the resource. For more information about management states, see Monitor CIDR usage by
    resource in the Amazon VPC IPAM User Guide."""

    MANAGED = "managed"
    UNMANAGED = "unmanaged"
    IGNORED = "ignored"

    __str__ = str.__str__


ManagementStateOrStr: TypeAlias = Annotated[ManagementState | str, open_enum_validator(ManagementState)]
