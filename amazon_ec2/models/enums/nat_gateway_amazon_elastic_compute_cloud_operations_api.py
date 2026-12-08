from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatGatewayAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The exclusion configuration for NAT gateway resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


NatGatewayAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    NatGatewayAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(NatGatewayAmazonElasticComputeCloudOperationsApi),
]
