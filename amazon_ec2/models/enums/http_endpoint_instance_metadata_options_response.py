from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointInstanceMetadataOptionsResponse(str, Enum):
    """Indicates whether the HTTP metadata endpoint on your instances is enabled or disabled. If the value is disabled,
    you cannot access your instance metadata."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointInstanceMetadataOptionsResponseOrStr: TypeAlias = Annotated[
    HttpEndpointInstanceMetadataOptionsResponse | str, open_enum_validator(HttpEndpointInstanceMetadataOptionsResponse)
]
