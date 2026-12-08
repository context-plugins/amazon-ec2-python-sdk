from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InternetGatewayAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The exclusion configuration for internet gateway resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


InternetGatewayAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    InternetGatewayAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(InternetGatewayAmazonElasticComputeCloudOperationsApi),
]
