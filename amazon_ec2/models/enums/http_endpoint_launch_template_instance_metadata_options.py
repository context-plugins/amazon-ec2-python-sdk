from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointLaunchTemplateInstanceMetadataOptions(str, Enum):
    """Enables or disables the HTTP metadata endpoint on your instances. If the parameter is not specified, the default
    state is enabled. If you specify a value of disabled, you will not be able to access your instance metadata."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointLaunchTemplateInstanceMetadataOptionsOrStr: TypeAlias = Annotated[
    HttpEndpointLaunchTemplateInstanceMetadataOptions | str,
    open_enum_validator(HttpEndpointLaunchTemplateInstanceMetadataOptions),
]
