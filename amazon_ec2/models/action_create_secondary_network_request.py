from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSecondaryNetworkRequest(SdkBaseModel):
    action: Literal["CreateSecondaryNetwork"] = Field(default="CreateSecondaryNetwork", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipv4_cidr_block: str = Field(alias="Ipv4CidrBlock")
    """The IPv4 CIDR block for the secondary network. The CIDR block size must be between /12 and /28."""

    network_type: Literal["rdma"] = Field(default="rdma", alias="NetworkType")
    """The type of secondary network."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the secondary network."""


class ActionCreateSecondaryNetworkRequestDict(TypedDict):
    action: Literal["CreateSecondaryNetwork"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    ipv4_cidr_block: str
    network_type: Literal["rdma"]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
