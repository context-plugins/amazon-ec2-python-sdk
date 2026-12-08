from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.exclusions_allowed import ExclusionsAllowedOrStr
from .enums.internet_gateway_block_mode_vpc_block_public_access_options import (
    InternetGatewayBlockModeVpcBlockPublicAccessOptionsOrStr,
)
from .enums.managed_by_vpc_block_public_access_options import ManagedByVpcBlockPublicAccessOptionsOrStr
from .enums.state_vpc_block_public_access_options import StateVpcBlockPublicAccessOptionsOrStr


class VpcBlockPublicAccessOptions(SdkBaseModel):
    aws_account_id: Optional[str] = Field(default=UNSET, alias="AwsAccountId")
    """An Amazon Web Services account ID."""

    aws_region: Optional[str] = Field(default=UNSET, alias="AwsRegion")
    """An Amazon Web Services Region."""

    state: Optional[StateVpcBlockPublicAccessOptionsOrStr] = Field(default=UNSET, alias="State")
    """The current state of VPC BPA."""

    internet_gateway_block_mode: Optional[InternetGatewayBlockModeVpcBlockPublicAccessOptionsOrStr] = Field(
        default=UNSET, alias="InternetGatewayBlockMode"
    )
    """The current mode of VPC BPA. off: VPC BPA is not enabled and traffic is allowed to and from internet gateways and
    egress-only internet gateways in this Region. block-bidirectional: Block all traffic to and from internet gateways
    and egress-only internet gateways in this Region (except for excluded VPCs and subnets). block-ingress: Block all
    internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and
    from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound
    connections to be established."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason for the current state."""

    last_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTimestamp")
    """The last time the VPC BPA mode was updated."""

    managed_by: Optional[ManagedByVpcBlockPublicAccessOptionsOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages the state of VPC BPA. Possible values include: account - The state is managed by the
    account. declarative-policy - The state is managed by a declarative policy and can't be modified by the account."""

    exclusions_allowed: Optional[ExclusionsAllowedOrStr] = Field(default=UNSET, alias="ExclusionsAllowed")
    """Determines if exclusions are allowed. If you have enabled VPC BPA at the Organization level, exclusions may be
    not-allowed. Otherwise, they are allowed."""


class VpcBlockPublicAccessOptionsDict(TypedDict):
    aws_account_id: NotRequired[str]
    aws_region: NotRequired[str]
    state: NotRequired[StateVpcBlockPublicAccessOptionsOrStr]
    internet_gateway_block_mode: NotRequired[InternetGatewayBlockModeVpcBlockPublicAccessOptionsOrStr]
    reason: NotRequired[str]
    last_update_timestamp: NotRequired[RFC3339DateTime]
    managed_by: NotRequired[ManagedByVpcBlockPublicAccessOptionsOrStr]
    exclusions_allowed: NotRequired[ExclusionsAllowedOrStr]
