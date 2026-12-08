from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachVolumeRequest(SdkBaseModel):
    device: str = Field(alias="Device")
    """The device name (for example, /dev/sdh or xvdh)."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    volume_id: str = Field(alias="VolumeId")
    """The ID of the EBS volume. The volume and instance must be within the same Availability Zone."""

    ebs_card_index: Optional[int] = Field(default=UNSET, alias="EbsCardIndex")
    """The index of the EBS card. Some instance types support multiple EBS cards. The default EBS card index is 0."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class AttachVolumeRequestDict(TypedDict):
    device: str
    instance_id: str
    volume_id: str
    ebs_card_index: NotRequired[int]
    dry_run: NotRequired[bool]
