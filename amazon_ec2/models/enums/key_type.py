from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyType(str, Enum):
    """The type of key pair. Note that ED25519 keys are not supported for Windows instances. Default: rsa"""

    RSA = "rsa"
    ED25519 = "ed25519"

    __str__ = str.__str__


KeyTypeOrStr: TypeAlias = Annotated[KeyType | str, open_enum_validator(KeyType)]
