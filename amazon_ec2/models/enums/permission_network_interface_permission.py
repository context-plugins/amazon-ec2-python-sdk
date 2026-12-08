from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionNetworkInterfacePermission(str, Enum):
    """The type of permission."""

    INSTANCE_ATTACH = "INSTANCE-ATTACH"
    EIP_ASSOCIATE = "EIP-ASSOCIATE"

    __str__ = str.__str__


PermissionNetworkInterfacePermissionOrStr: TypeAlias = Annotated[
    PermissionNetworkInterfacePermission | str, open_enum_validator(PermissionNetworkInterfacePermission)
]
