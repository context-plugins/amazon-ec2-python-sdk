from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DetachNetworkInterfaceRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    attachment_id: str = Field(alias="AttachmentId")
    """The ID of the attachment."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """Specifies whether to force a detachment. Use the Force parameter only as a last resort to detach a network
    interface from a failed instance. If you use the Force parameter to detach a network interface, you might not be
    able to attach a different network interface to the same index on the instance without first stopping and starting
    the instance. If you force the detachment of a network interface, the instance metadata might not get updated. This
    means that the attributes associated with the detached network interface might still be visible. The instance
    metadata will get updated when you stop"""


class DetachNetworkInterfaceRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    attachment_id: str
    force: NotRequired[bool]
