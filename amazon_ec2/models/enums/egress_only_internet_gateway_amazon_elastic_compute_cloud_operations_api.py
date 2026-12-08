from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The exclusion configuration for egress-only internet gateway resource."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(EgressOnlyInternetGatewayAmazonElasticComputeCloudOperationsApi),
]
