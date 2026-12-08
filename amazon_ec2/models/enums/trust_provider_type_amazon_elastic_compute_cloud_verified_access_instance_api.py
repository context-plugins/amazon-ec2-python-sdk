from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessInstanceApi(str, Enum):
    """The type of trust provider (user- or device-based)."""

    USER = "user"
    DEVICE = "device"

    __str__ = str.__str__


TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessInstanceApiOrStr: TypeAlias = Annotated[
    TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessInstanceApi | str,
    open_enum_validator(TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessInstanceApi),
]
