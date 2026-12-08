from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudNatGatewayApi(str, Enum):
    """The address status."""

    ASSIGNING = "assigning"
    UNASSIGNING = "unassigning"
    ASSOCIATING = "associating"
    DISASSOCIATING = "disassociating"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudNatGatewayApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudNatGatewayApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudNatGatewayApi),
]
