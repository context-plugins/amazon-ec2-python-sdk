from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_tag_key_value_request_pair import CustomTagKeyValueRequestPair, CustomTagKeyValueRequestPairDict


class ActionAssociateApplicationStatusCheckRequest(SdkBaseModel):
    action: Literal["AssociateApplicationStatusCheck"] = Field(
        default="AssociateApplicationStatusCheck", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    application_status_check_id: str = Field(alias="ApplicationStatusCheckId")
    """The ID of the application status check to associate."""

    target_tag_associations: Optional[list[CustomTagKeyValueRequestPair]] = Field(
        default=UNSET, alias="TargetTagAssociations"
    )
    """The tags to associate the application status check with. Each tag is a key-value pair. When you associate tags,
    the application status check automatically monitors all instances that have the specified tags."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the instances to associate with the application status check."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one
    time. If you retry a request with the same token, the service ignores the request but does not return an error. For
    more information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateApplicationStatusCheckRequestDict(TypedDict):
    action: Literal["AssociateApplicationStatusCheck"]
    version: Literal["2016-11-15"]
    application_status_check_id: str
    target_tag_associations: NotRequired[list[CustomTagKeyValueRequestPairDict]]
    instance_ids: NotRequired[list[str]]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
