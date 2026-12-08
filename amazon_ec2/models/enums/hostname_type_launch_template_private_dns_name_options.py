from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostnameTypeLaunchTemplatePrivateDnsNameOptions(str, Enum):
    """The type of hostname to assign to an instance."""

    IP_NAME = "ip-name"
    RESOURCE_NAME = "resource-name"

    __str__ = str.__str__


HostnameTypeLaunchTemplatePrivateDnsNameOptionsOrStr: TypeAlias = Annotated[
    HostnameTypeLaunchTemplatePrivateDnsNameOptions | str,
    open_enum_validator(HostnameTypeLaunchTemplatePrivateDnsNameOptions),
]
