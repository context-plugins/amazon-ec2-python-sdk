from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.architecture_type import ArchitectureTypeOrStr
from .enums.virtualization_type_amazon_elastic_compute_cloud_operations_api import (
    VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict


class InstanceRequirementsWithMetadataRequest(SdkBaseModel):
    architecture_types: Optional[list[ArchitectureTypeOrStr]] = Field(default=UNSET, alias="ArchitectureTypes")
    """The architecture type."""

    virtualization_types: Optional[list[VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr]] = Field(
        default=UNSET, alias="VirtualizationTypes"
    )
    """The virtualization type."""

    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="InstanceRequirements")


class InstanceRequirementsWithMetadataRequestDict(TypedDict):
    architecture_types: NotRequired[list[ArchitectureTypeOrStr]]
    virtualization_types: NotRequired[list[VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr]]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
