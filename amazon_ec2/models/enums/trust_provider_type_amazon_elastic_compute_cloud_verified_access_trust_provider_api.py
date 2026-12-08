from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApi(str, Enum):
    """The type of Verified Access trust provider."""

    USER = "user"
    DEVICE = "device"

    __str__ = str.__str__


TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApiOrStr: TypeAlias = Annotated[
    TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApi | str,
    open_enum_validator(TrustProviderTypeAmazonElasticComputeCloudVerifiedAccessTrustProviderApi),
]
