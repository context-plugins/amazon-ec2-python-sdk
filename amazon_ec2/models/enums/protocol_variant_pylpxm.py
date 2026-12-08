from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolVariantPylpxm(str, Enum):
    """The protocol to use for the health check. Valid values: http | https."""

    HTTP = "http"
    HTTPS = "https"

    __str__ = str.__str__


ProtocolVariantPylpxmOrStr: TypeAlias = Annotated[
    ProtocolVariantPylpxm | str, open_enum_validator(ProtocolVariantPylpxm)
]
