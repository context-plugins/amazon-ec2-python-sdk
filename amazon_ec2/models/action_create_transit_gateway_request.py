from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict
from .transit_gateway_request_options import TransitGatewayRequestOptions, TransitGatewayRequestOptionsDict


class ActionCreateTransitGatewayRequest(SdkBaseModel):
    action: Literal["CreateTransitGateway"] = Field(default="CreateTransitGateway", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the transit gateway."""

    options: Optional[TransitGatewayRequestOptions] = Field(default=UNSET, alias="Options")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the transit gateway."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayRequestDict(TypedDict):
    action: Literal["CreateTransitGateway"]
    version: Literal["2016-11-15"]
    description: NotRequired[str]
    options: NotRequired[TransitGatewayRequestOptionsDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
