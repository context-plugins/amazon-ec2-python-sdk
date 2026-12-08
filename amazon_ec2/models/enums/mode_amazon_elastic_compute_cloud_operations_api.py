from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The encryption mode for the account-level VPC Encryption Control configuration."""

    UNMANAGED = "unmanaged"
    ATTEMPT_MONITOR = "attempt-monitor"
    ATTEMPT_ENFORCE = "attempt-enforce"

    __str__ = str.__str__


ModeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    ModeAmazonElasticComputeCloudOperationsApi | str, open_enum_validator(ModeAmazonElasticComputeCloudOperationsApi)
]
