from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateEgressOnlyInternetGatewayRequest(SdkBaseModel):
    action: Literal["CreateEgressOnlyInternetGateway"] = Field(
        default="CreateEgressOnlyInternetGateway", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC for which to create the egress-only internet gateway."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the egress-only internet gateway."""


class ActionCreateEgressOnlyInternetGatewayRequestDict(TypedDict):
    action: Literal["CreateEgressOnlyInternetGateway"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    vpc_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
