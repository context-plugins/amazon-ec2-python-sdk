from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_transit_gateway_attachment_type import DestinationTransitGatewayAttachmentTypeOrStr
from .enums.metered_account_amazon_elastic_compute_cloud_transit_gateway_metering_policy_entry_api import (
    MeteredAccountAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr,
)
from .enums.source_transit_gateway_attachment_type import SourceTransitGatewayAttachmentTypeOrStr


class ActionCreateTransitGatewayMeteringPolicyEntryRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayMeteringPolicyEntry"] = Field(
        default="CreateTransitGatewayMeteringPolicyEntry", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_metering_policy_id: str = Field(alias="TransitGatewayMeteringPolicyId")
    """The ID of the transit gateway metering policy to add the entry to."""

    policy_rule_number: int = Field(alias="PolicyRuleNumber")
    """The rule number for the metering policy entry. Rules are processed in order from lowest to highest number."""

    source_transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="SourceTransitGatewayAttachmentId")
    """The ID of the source transit gateway attachment for traffic matching."""

    source_transit_gateway_attachment_type: Optional[SourceTransitGatewayAttachmentTypeOrStr] = Field(
        default=UNSET, alias="SourceTransitGatewayAttachmentType"
    )
    """The type of the source transit gateway attachment for traffic matching. Note that the tgw-peering resource type
    has been deprecated. To configure metering policies for Connect, use the transport attachment type."""

    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block for traffic matching."""

    source_port_range: Optional[str] = Field(default=UNSET, alias="SourcePortRange")
    """The source port range for traffic matching."""

    destination_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="DestinationTransitGatewayAttachmentId"
    )
    """The ID of the destination transit gateway attachment for traffic matching."""

    destination_transit_gateway_attachment_type: Optional[DestinationTransitGatewayAttachmentTypeOrStr] = Field(
        default=UNSET, alias="DestinationTransitGatewayAttachmentType"
    )
    """The type of the destination transit gateway attachment for traffic matching. Note that the tgw-peering resource
    type has been deprecated. To configure metering policies for Connect, use the transport attachment type."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block for traffic matching."""

    destination_port_range: Optional[str] = Field(default=UNSET, alias="DestinationPortRange")
    """The destination port range for traffic matching."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol for traffic matching (1, 6, 17, etc.)."""

    metered_account: MeteredAccountAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr = Field(
        alias="MeteredAccount"
    )
    """The Amazon Web Services account ID to which the metered traffic should be attributed."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayMeteringPolicyEntryRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayMeteringPolicyEntry"]
    version: Literal["2016-11-15"]
    transit_gateway_metering_policy_id: str
    policy_rule_number: int
    source_transit_gateway_attachment_id: NotRequired[str]
    source_transit_gateway_attachment_type: NotRequired[SourceTransitGatewayAttachmentTypeOrStr]
    source_cidr_block: NotRequired[str]
    source_port_range: NotRequired[str]
    destination_transit_gateway_attachment_id: NotRequired[str]
    destination_transit_gateway_attachment_type: NotRequired[DestinationTransitGatewayAttachmentTypeOrStr]
    destination_cidr_block: NotRequired[str]
    destination_port_range: NotRequired[str]
    protocol: NotRequired[str]
    metered_account: MeteredAccountAmazonElasticComputeCloudTransitGatewayMeteringPolicyEntryApiOrStr
    dry_run: NotRequired[bool]
