from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_spot_fleet_tag_specification import ResourceTypeSpotFleetTagSpecificationOrStr
from .tag_model import TagModel, TagModelDict


class SpotFleetTagSpecification(SdkBaseModel):
    resource_type: Optional[ResourceTypeSpotFleetTagSpecificationOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource. Currently, the only resource type that is supported is instance. To tag the Spot Fleet
    request on creation, use the TagSpecifications parameter in SpotFleetRequestConfigData ."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""


class SpotFleetTagSpecificationDict(TypedDict):
    resource_type: NotRequired[ResourceTypeSpotFleetTagSpecificationOrStr]
    tags: NotRequired[list[TagModelDict]]
