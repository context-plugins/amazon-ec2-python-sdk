from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateLocalGatewayRouteTableRequest(SdkBaseModel):
    local_gateway_id: str = Field(alias="LocalGatewayId")
    """The ID of the local gateway."""

    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """The mode of the local gateway route table."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags assigned to the local gateway route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateLocalGatewayRouteTableRequestDict(TypedDict):
    local_gateway_id: str
    mode: NotRequired[ModeOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
