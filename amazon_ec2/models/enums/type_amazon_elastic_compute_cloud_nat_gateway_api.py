from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudNatGatewayApi(str, Enum):
    """The type of appliance attached to the NAT Gateway. For network firewall proxy functionality, this will be
    "network-firewall-proxy"."""

    NETWORK_FIREWALL_PROXY = "network-firewall-proxy"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudNatGatewayApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudNatGatewayApi | str, open_enum_validator(TypeAmazonElasticComputeCloudNatGatewayApi)
]
