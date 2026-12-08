from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_state import EncryptionStateOrStr


class EncryptionSupportAmazonElasticComputeCloudTransitGatewayApi(SdkBaseModel):
    encryption_state: Optional[EncryptionStateOrStr] = Field(default=UNSET, alias="EncryptionState")
    """The current encryption state of the resource."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """A message describing the encryption state."""


class EncryptionSupportAmazonElasticComputeCloudTransitGatewayApiDict(TypedDict):
    encryption_state: NotRequired[EncryptionStateOrStr]
    state_message: NotRequired[str]
