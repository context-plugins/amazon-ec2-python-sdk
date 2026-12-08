from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderTypeVariantRzojql(str, Enum):
    """The type of trust provider."""

    USER = "user"
    DEVICE = "device"

    __str__ = str.__str__


TrustProviderTypeVariantRzojqlOrStr: TypeAlias = Annotated[
    TrustProviderTypeVariantRzojql | str, open_enum_validator(TrustProviderTypeVariantRzojql)
]
