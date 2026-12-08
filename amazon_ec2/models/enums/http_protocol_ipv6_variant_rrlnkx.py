from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpProtocolIpv6VariantRrlnkx(str, Enum):
    """Enables or disables the IPv6 endpoint for the instance metadata service. Applies only if you enabled the HTTP
    metadata endpoint."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


HttpProtocolIpv6VariantRrlnkxOrStr: TypeAlias = Annotated[
    HttpProtocolIpv6VariantRrlnkx | str, open_enum_validator(HttpProtocolIpv6VariantRrlnkx)
]
