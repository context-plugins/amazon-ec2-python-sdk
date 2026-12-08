from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionSupport(str, Enum):
    """Indicates whether data is encrypted at rest."""

    UNSUPPORTED = "unsupported"
    REQUIRED = "required"

    __str__ = str.__str__


EncryptionSupportOrStr: TypeAlias = Annotated[EncryptionSupport | str, open_enum_validator(EncryptionSupport)]
