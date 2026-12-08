from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointInstanceMetadataOptionsRequest(str, Enum):
    """Enables or disables the HTTP metadata endpoint on your instances. If you specify a value of disabled, you cannot
    access your instance metadata. Default: enabled"""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointInstanceMetadataOptionsRequestOrStr: TypeAlias = Annotated[
    HttpEndpointInstanceMetadataOptionsRequest | str, open_enum_validator(HttpEndpointInstanceMetadataOptionsRequest)
]
