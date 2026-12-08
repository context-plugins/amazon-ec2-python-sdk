from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_transit_gateway_connect_request_options import (
    CreateTransitGatewayConnectRequestOptions,
    CreateTransitGatewayConnectRequestOptionsDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTransitGatewayConnectRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayConnect"] = Field(default="CreateTransitGatewayConnect", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transport_transit_gateway_attachment_id: str = Field(alias="TransportTransitGatewayAttachmentId")
    """The ID of the transit gateway attachment. You can specify a VPC attachment or Amazon Web Services Direct Connect
    attachment."""

    options: CreateTransitGatewayConnectRequestOptions = Field(alias="Options")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Connect attachment."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayConnectRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayConnect"]
    version: Literal["2016-11-15"]
    transport_transit_gateway_attachment_id: str
    options: CreateTransitGatewayConnectRequestOptionsDict
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
