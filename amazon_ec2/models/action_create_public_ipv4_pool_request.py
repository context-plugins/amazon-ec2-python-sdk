from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreatePublicIpv4PoolRequest(SdkBaseModel):
    action: Literal["CreatePublicIpv4Pool"] = Field(default="CreatePublicIpv4Pool", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is
    assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see Local
    Zone availability in the Amazon EC2 User Guide."""


class ActionCreatePublicIpv4PoolRequestDict(TypedDict):
    action: Literal["CreatePublicIpv4Pool"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    network_border_group: NotRequired[str]
