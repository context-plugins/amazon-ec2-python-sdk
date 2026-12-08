from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.architecture_type import ArchitectureTypeOrStr
from .enums.virtualization_type_amazon_elastic_compute_cloud_operations_api import (
    VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr,
)
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict


class ActionGetInstanceTypesFromInstanceRequirementsRequest(SdkBaseModel):
    action: Literal["GetInstanceTypesFromInstanceRequirements"] = Field(
        default="GetInstanceTypesFromInstanceRequirements", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    architecture_types: list[ArchitectureTypeOrStr] = Field(alias="ArchitectureTypes")
    """The processor architecture type."""

    virtualization_types: list[VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        alias="VirtualizationTypes"
    )
    """The virtualization type."""

    instance_requirements: InstanceRequirementsRequest = Field(alias="InstanceRequirements")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class ActionGetInstanceTypesFromInstanceRequirementsRequestDict(TypedDict):
    action: Literal["GetInstanceTypesFromInstanceRequirements"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    architecture_types: list[ArchitectureTypeOrStr]
    virtualization_types: list[VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr]
    instance_requirements: InstanceRequirementsRequestDict
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    context: NotRequired[str]
