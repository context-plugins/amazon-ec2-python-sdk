from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_snapshot_return_code import DeleteSnapshotReturnCode, DeleteSnapshotReturnCodeDict


class DeregisterImageResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, it returns an error."""

    delete_snapshot_results: Optional[list[DeleteSnapshotReturnCode]] = Field(
        default=UNSET, alias="DeleteSnapshotResults"
    )
    """The deletion result for each snapshot associated with the AMI, including the snapshot ID and its success or error
    code."""


class DeregisterImageResultDict(TypedDict):
    return_: NotRequired[bool]
    delete_snapshot_results: NotRequired[list[DeleteSnapshotReturnCodeDict]]
