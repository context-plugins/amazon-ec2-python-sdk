from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table import TransitGatewayPolicyTable, TransitGatewayPolicyTableDict


class DescribeTransitGatewayPolicyTablesResult(SdkBaseModel):
    transit_gateway_policy_tables: Optional[list[TransitGatewayPolicyTable]] = Field(
        default=UNSET, alias="TransitGatewayPolicyTables"
    )
    """Describes the transit gateway policy tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class DescribeTransitGatewayPolicyTablesResultDict(TypedDict):
    transit_gateway_policy_tables: NotRequired[list[TransitGatewayPolicyTableDict]]
    next_token: NotRequired[str]
