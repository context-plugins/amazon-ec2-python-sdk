from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableIpamPolicyRequest(SdkBaseModel):
    action: Literal["EnableIpamPolicy"] = Field(default="EnableIpamPolicy", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_policy_id: str = Field(alias="IpamPolicyId")
    """The ID of the IPAM policy to enable."""

    organization_target_id: Optional[str] = Field(default=UNSET, alias="OrganizationTargetId")
    """A target can be an individual Amazon Web Services account or an entity within an Amazon Web Services Organization
    to which an IPAM policy can be applied. The ID of the Amazon Web Services Organizations target for which to enable
    the IPAM policy. This parameter is required only when IPAM is integrated with Amazon Web Services Organizations.
    When IPAM is not integrated with Amazon Web Services Organizations, omit this parameter and the policy will apply to
    the current account."""


class ActionEnableIpamPolicyRequestDict(TypedDict):
    action: Literal["EnableIpamPolicy"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_policy_id: str
    organization_target_id: NotRequired[str]
