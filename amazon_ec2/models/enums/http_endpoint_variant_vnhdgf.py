from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpEndpointVariantVnhdgf(str, Enum):
    """Enables or disables the HTTP metadata endpoint on your instances. If this parameter is not specified, the
    existing state is maintained. If you specify a value of disabled, you cannot access your instance metadata."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpEndpointVariantVnhdgfOrStr: TypeAlias = Annotated[
    HttpEndpointVariantVnhdgf | str, open_enum_validator(HttpEndpointVariantVnhdgf)
]
