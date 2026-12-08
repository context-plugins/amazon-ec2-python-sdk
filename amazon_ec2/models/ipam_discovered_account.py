from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ipam_discovery_failure_reason import IpamDiscoveryFailureReason, IpamDiscoveryFailureReasonDict


class IpamDiscoveredAccount(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account ID."""

    discovery_region: Optional[str] = Field(default=UNSET, alias="DiscoveryRegion")
    """The Amazon Web Services Region that the account information is returned from. An account can be discovered in
    multiple regions and will have a separate discovered account for each Region."""

    failure_reason: Optional[IpamDiscoveryFailureReason] = Field(default=UNSET, alias="FailureReason")
    last_attempted_discovery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAttemptedDiscoveryTime")
    """The last attempted resource discovery time."""

    last_successful_discovery_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="LastSuccessfulDiscoveryTime"
    )
    """The last successful resource discovery time."""

    organizational_unit_id: Optional[str] = Field(default=UNSET, alias="OrganizationalUnitId")
    """The ID of an Organizational Unit in Amazon Web Services Organizations."""


class IpamDiscoveredAccountDict(TypedDict):
    account_id: NotRequired[str]
    discovery_region: NotRequired[str]
    failure_reason: NotRequired[IpamDiscoveryFailureReasonDict]
    last_attempted_discovery_time: NotRequired[RFC3339DateTime]
    last_successful_discovery_time: NotRequired[RFC3339DateTime]
    organizational_unit_id: NotRequired[str]
