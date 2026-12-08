from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopePayerResponsibilityEntry(str, Enum):
    """The scope of usage/charges."""

    VPC_ENDPOINT_CHARGES = "vpc-endpoint-charges"
    RESOURCE_GATEWAY_CHARGES = "resource-gateway-charges"

    __str__ = str.__str__


ScopePayerResponsibilityEntryOrStr: TypeAlias = Annotated[
    ScopePayerResponsibilityEntry | str, open_enum_validator(ScopePayerResponsibilityEntry)
]
