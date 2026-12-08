from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_code import ReturnCodeOrStr


class DeleteSnapshotReturnCode(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    return_code: Optional[ReturnCodeOrStr] = Field(default=UNSET, alias="ReturnCode")
    """The result code from the snapshot deletion attempt. Possible values: success - The snapshot was successfully
    deleted. skipped - The snapshot was not deleted because it's associated with other AMIs. missing-permissions - The
    snapshot was not deleted because the role lacks DeleteSnapshot permissions. For more information, see How Amazon EBS
    works with IAM. internal-error - The snapshot was not deleted due to a server error. client-error - The snapshot was
    not deleted due to a client configuration error. For details about an error, check the DeleteSnapshot event in the
    CloudTrail event history. F"""


class DeleteSnapshotReturnCodeDict(TypedDict):
    snapshot_id: NotRequired[str]
    return_code: NotRequired[ReturnCodeOrStr]
