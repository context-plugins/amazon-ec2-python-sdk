from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProtocolAmazonElasticComputeCloudTransitGatewayConnectApi(str, Enum):
    """The tunnel protocol."""

    GRE = "gre"

    __str__ = str.__str__


ProtocolAmazonElasticComputeCloudTransitGatewayConnectApiOrStr: TypeAlias = Annotated[
    ProtocolAmazonElasticComputeCloudTransitGatewayConnectApi | str,
    open_enum_validator(ProtocolAmazonElasticComputeCloudTransitGatewayConnectApi),
]
