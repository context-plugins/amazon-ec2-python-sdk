from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_policy_organization_target import IpamPolicyOrganizationTarget, IpamPolicyOrganizationTargetDict


class GetIpamPolicyOrganizationTargetsResult(SdkBaseModel):
    organization_targets: Optional[list[IpamPolicyOrganizationTarget]] = Field(
        default=UNSET, alias="OrganizationTargets"
    )
    """The IDs of the Amazon Web Services Organizations targets. A target can be an individual Amazon Web Services
    account or an entity within an Amazon Web Services Organization to which an IPAM policy can be applied."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamPolicyOrganizationTargetsResultDict(TypedDict):
    organization_targets: NotRequired[list[IpamPolicyOrganizationTargetDict]]
    next_token: NotRequired[str]
