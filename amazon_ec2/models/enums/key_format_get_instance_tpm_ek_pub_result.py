from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyFormatGetInstanceTpmEkPubResult(str, Enum):
    """The public endorsement key format."""

    DER = "der"
    TPMT = "tpmt"

    __str__ = str.__str__


KeyFormatGetInstanceTpmEkPubResultOrStr: TypeAlias = Annotated[
    KeyFormatGetInstanceTpmEkPubResult | str, open_enum_validator(KeyFormatGetInstanceTpmEkPubResult)
]
