from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApi(str, Enum):
    """The state of the transit gateway policy table entry."""

    ACTIVE = "active"
    DELETED = "deleted"

    __str__ = str.__str__


StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudTransitGatewayPolicyTableEntryApi),
]
