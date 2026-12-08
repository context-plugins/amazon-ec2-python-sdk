from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PayerResponsibilityType(str, Enum):
    """The Amazon Web Services account to which the usage is charged."""

    VPC_ENDPOINT_ACCOUNT = "vpc-endpoint-account"
    RESOURCE_GATEWAY_ACCOUNT = "resource-gateway-account"
    VPC_ENDPOINT_SERVICE_ACCOUNT = "vpc-endpoint-service-account"

    __str__ = str.__str__


PayerResponsibilityTypeOrStr: TypeAlias = Annotated[
    PayerResponsibilityType | str, open_enum_validator(PayerResponsibilityType)
]
