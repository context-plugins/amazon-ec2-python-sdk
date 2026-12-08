from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Permission(str, Enum):
    """The type of permission to grant."""

    INSTANCE_ATTACH = "INSTANCE-ATTACH"
    EIP_ASSOCIATE = "EIP-ASSOCIATE"

    __str__ = str.__str__


PermissionOrStr: TypeAlias = Annotated[Permission | str, open_enum_validator(Permission)]
