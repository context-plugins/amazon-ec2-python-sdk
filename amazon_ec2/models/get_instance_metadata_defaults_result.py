from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_metadata_defaults_response import InstanceMetadataDefaultsResponse, InstanceMetadataDefaultsResponseDict


class GetInstanceMetadataDefaultsResult(SdkBaseModel):
    account_level: Optional[InstanceMetadataDefaultsResponse] = Field(default=UNSET, alias="AccountLevel")


class GetInstanceMetadataDefaultsResultDict(TypedDict):
    account_level: NotRequired[InstanceMetadataDefaultsResponseDict]
