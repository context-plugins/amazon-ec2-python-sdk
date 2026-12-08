from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeVpcendpointcharges(str, Enum):
    """The scope of usage/charges for which the billing account is being modified."""

    VPC_ENDPOINT_CHARGES = "vpc-endpoint-charges"
    RESOURCE_GATEWAY_CHARGES = "resource-gateway-charges"

    __str__ = str.__str__


ScopeVpcendpointchargesOrStr: TypeAlias = Annotated[
    ScopeVpcendpointcharges | str, open_enum_validator(ScopeVpcendpointcharges)
]
