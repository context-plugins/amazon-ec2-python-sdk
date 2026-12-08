from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VolumeDetail(SdkBaseModel):
    size: int = Field(alias="Size")
    """The size of the volume, in GiB."""


class VolumeDetailDict(TypedDict):
    size: int
