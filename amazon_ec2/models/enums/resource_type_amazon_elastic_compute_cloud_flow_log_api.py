from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAmazonElasticComputeCloudFlowLogApi(str, Enum):
    """The type of resource to monitor."""

    VPC = "VPC"
    SUBNET = "Subnet"
    NETWORK_INTERFACE = "NetworkInterface"
    TRANSIT_GATEWAY = "TransitGateway"
    TRANSIT_GATEWAY_ATTACHMENT = "TransitGatewayAttachment"
    REGIONAL_NAT_GATEWAY = "RegionalNatGateway"
    CORE_NETWORK = "CoreNetwork"
    CORE_NETWORK_EDGE = "CoreNetworkEdge"
    CORE_NETWORK_ATTACHMENT = "CoreNetworkAttachment"

    __str__ = str.__str__


ResourceTypeAmazonElasticComputeCloudFlowLogApiOrStr: TypeAlias = Annotated[
    ResourceTypeAmazonElasticComputeCloudFlowLogApi | str,
    open_enum_validator(ResourceTypeAmazonElasticComputeCloudFlowLogApi),
]
