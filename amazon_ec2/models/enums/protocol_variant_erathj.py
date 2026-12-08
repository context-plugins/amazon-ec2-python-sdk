from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolVariantErathj(str, Enum):
    """The IP protocol."""

    HTTP = "http"
    HTTPS = "https"
    TCP = "tcp"

    __str__ = str.__str__


ProtocolVariantErathjOrStr: TypeAlias = Annotated[
    ProtocolVariantErathj | str, open_enum_validator(ProtocolVariantErathj)
]
