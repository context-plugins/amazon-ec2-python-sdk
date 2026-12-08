from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApi(str, Enum):
    """Token status."""

    VALID = "valid"
    EXPIRED = "expired"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudIpamExternalResourceVerificationTokenApi),
]
