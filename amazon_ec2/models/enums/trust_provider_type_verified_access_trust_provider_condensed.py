from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderTypeVerifiedAccessTrustProviderCondensed(str, Enum):
    """The type of trust provider (user- or device-based)."""

    USER = "user"
    DEVICE = "device"

    __str__ = str.__str__


TrustProviderTypeVerifiedAccessTrustProviderCondensedOrStr: TypeAlias = Annotated[
    TrustProviderTypeVerifiedAccessTrustProviderCondensed | str,
    open_enum_validator(TrustProviderTypeVerifiedAccessTrustProviderCondensed),
]
