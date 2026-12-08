from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceAttachmentChanges(SdkBaseModel):
    default_ena_queue_count: Optional[bool] = Field(default=UNSET, alias="DefaultEnaQueueCount")
    """The default number of the ENA queues."""

    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues to be created with the instance."""

    attachment_id: Optional[str] = Field(default=UNSET, alias="AttachmentId")
    """The ID of the network interface attachment."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the network interface is deleted when the instance is terminated."""


class NetworkInterfaceAttachmentChangesDict(TypedDict):
    default_ena_queue_count: NotRequired[bool]
    ena_queue_count: NotRequired[int]
    attachment_id: NotRequired[str]
    delete_on_termination: NotRequired[bool]
