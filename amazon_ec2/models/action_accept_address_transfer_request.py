from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAcceptAddressTransferRequest(SdkBaseModel):
    action: Literal["AcceptAddressTransfer"] = Field(default="AcceptAddressTransfer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    address: str = Field(alias="Address")
    """The Elastic IP address you are accepting for transfer."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the
    tag value as the filter value. For example, to find all resources that have a tag with the key Owner and the value
    TeamA, specify tag:Owner for the filter name and TeamA for the filter value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAcceptAddressTransferRequestDict(TypedDict):
    action: Literal["AcceptAddressTransfer"]
    version: Literal["2016-11-15"]
    address: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
