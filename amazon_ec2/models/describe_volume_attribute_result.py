from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .product_code import ProductCode, ProductCodeDict


class DescribeVolumeAttributeResult(SdkBaseModel):
    auto_enable_io: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="AutoEnableIO")
    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """A list of product codes."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume."""


class DescribeVolumeAttributeResultDict(TypedDict):
    auto_enable_io: NotRequired[AttributeBooleanValueDict]
    product_codes: NotRequired[list[ProductCodeDict]]
    volume_id: NotRequired[str]
