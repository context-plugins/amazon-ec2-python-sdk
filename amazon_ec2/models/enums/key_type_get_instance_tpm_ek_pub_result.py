from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyTypeGetInstanceTpmEkPubResult(str, Enum):
    """The public endorsement key type."""

    RSA_2048 = "rsa-2048"
    ECC_SEC_P384 = "ecc-sec-p384"

    __str__ = str.__str__


KeyTypeGetInstanceTpmEkPubResultOrStr: TypeAlias = Annotated[
    KeyTypeGetInstanceTpmEkPubResult | str, open_enum_validator(KeyTypeGetInstanceTpmEkPubResult)
]
