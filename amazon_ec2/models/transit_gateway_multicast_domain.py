from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_transit_gateway_multicast_domain import StateTransitGatewayMulticastDomainOrStr
from .tag_model import TagModel, TagModelDict
from .transit_gateway_multicast_domain_options import (
    TransitGatewayMulticastDomainOptions,
    TransitGatewayMulticastDomainOptionsDict,
)


class TransitGatewayMulticastDomain(SdkBaseModel):
    transit_gateway_multicast_domain_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    transit_gateway_multicast_domain_arn: Optional[str] = Field(default=UNSET, alias="TransitGatewayMulticastDomainArn")
    """The Amazon Resource Name (ARN) of the transit gateway multicast domain."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the transit gateway multicast domain."""

    options: Optional[TransitGatewayMulticastDomainOptions] = Field(default=UNSET, alias="Options")
    state: Optional[StateTransitGatewayMulticastDomainOrStr] = Field(default=UNSET, alias="State")
    """The state of the transit gateway multicast domain."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the transit gateway multicast domain was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the transit gateway multicast domain."""


class TransitGatewayMulticastDomainDict(TypedDict):
    transit_gateway_multicast_domain_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    transit_gateway_multicast_domain_arn: NotRequired[str]
    owner_id: NotRequired[str]
    options: NotRequired[TransitGatewayMulticastDomainOptionsDict]
    state: NotRequired[StateTransitGatewayMulticastDomainOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
