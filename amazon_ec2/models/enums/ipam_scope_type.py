from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpamScopeType(str, Enum):
    """In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two default scopes. Each scope
    represents the IP space for a single network. The private scope is intended for all private IP address space. The
    public scope is intended for all public IP address space. Scopes enable you to reuse IP addresses across multiple
    unconnected networks without causing IP address overlap or conflict."""

    PUBLIC = "public"
    PRIVATE = "private"

    __str__ = str.__str__


IpamScopeTypeOrStr: TypeAlias = Annotated[IpamScopeType | str, open_enum_validator(IpamScopeType)]
