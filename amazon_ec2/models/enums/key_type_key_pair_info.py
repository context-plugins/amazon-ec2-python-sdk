from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyTypeKeyPairInfo(str, Enum):
    """The type of key pair."""

    RSA = "rsa"
    ED25519 = "ed25519"

    __str__ = str.__str__


KeyTypeKeyPairInfoOrStr: TypeAlias = Annotated[KeyTypeKeyPairInfo | str, open_enum_validator(KeyTypeKeyPairInfo)]
