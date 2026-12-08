from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeregisterImageRequest(SdkBaseModel):
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    delete_associated_snapshots: Optional[bool] = Field(default=UNSET, alias="DeleteAssociatedSnapshots")
    """Specifies whether to delete the snapshots associated with the AMI during deregistration. If a snapshot is
    associated with multiple AMIs, it is not deleted, regardless of this setting. Default: The snapshots are not
    deleted."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeregisterImageRequestDict(TypedDict):
    image_id: str
    delete_associated_snapshots: NotRequired[bool]
    dry_run: NotRequired[bool]
