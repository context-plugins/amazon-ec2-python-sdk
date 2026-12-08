from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeInstance(str, Enum):
    """The resource type for the tag keys associated with the Flow Logs Amazon EC2 Tags feature fields in your custom
    log format."""

    NETWORK_INTERFACE = "network-interface"
    INSTANCE = "instance"
    AUTO_SCALING_GROUP = "auto-scaling-group"

    __str__ = str.__str__


ResourceTypeInstanceOrStr: TypeAlias = Annotated[ResourceTypeInstance | str, open_enum_validator(ResourceTypeInstance)]
