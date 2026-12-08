from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessLogKinesisDataFirehoseDestinationOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether logging is enabled."""

    delivery_stream: Optional[str] = Field(default=UNSET, alias="DeliveryStream")
    """The ID of the delivery stream."""


class VerifiedAccessLogKinesisDataFirehoseDestinationOptionsDict(TypedDict):
    enabled: bool
    delivery_stream: NotRequired[str]
