from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointNopreference(str, Enum):
    """Enables or disables the IMDS endpoint on an instance. When disabled, the instance metadata can't be accessed."""

    DISABLED = "disabled"
    ENABLED = "enabled"
    NO_PREFERENCE = "no-preference"

    __str__ = str.__str__


HttpEndpointNopreferenceOrStr: TypeAlias = Annotated[
    HttpEndpointNopreference | str, open_enum_validator(HttpEndpointNopreference)
]
