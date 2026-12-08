from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyFormat(str, Enum):
    """The format of the key pair. Default: pem"""

    PEM = "pem"
    PPK = "ppk"

    __str__ = str.__str__


KeyFormatOrStr: TypeAlias = Annotated[KeyFormat | str, open_enum_validator(KeyFormat)]
