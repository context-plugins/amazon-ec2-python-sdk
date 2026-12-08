from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpoint(str, Enum):
    """Enables or disables the HTTP metadata endpoint on your instances. enabled - The HTTP metadata endpoint is
    enabled. disabled - The HTTP metadata endpoint is disabled."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointOrStr: TypeAlias = Annotated[HttpEndpoint | str, open_enum_validator(HttpEndpoint)]
