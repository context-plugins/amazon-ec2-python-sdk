from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudVpnGatewayApi(str, Enum):
    """The type of VPN connection the virtual private gateway supports."""

    IPSEC_1 = "ipsec.1"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudVpnGatewayApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudVpnGatewayApi | str, open_enum_validator(TypeAmazonElasticComputeCloudVpnGatewayApi)
]
