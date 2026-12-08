from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operator_request import OperatorRequest, OperatorRequestDict
from .request_launch_template_data import RequestLaunchTemplateData, RequestLaunchTemplateDataDict
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class ActionCreateLaunchTemplateRequest(SdkBaseModel):
    action: Literal["CreateLaunchTemplate"] = Field(default="CreateLaunchTemplate", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier you provide to ensure the idempotency of the request. If a client token isn't
    specified, a randomly generated token is used in the request to ensure idempotency. For more information, see
    Ensuring idempotency. Constraint: Maximum 128 ASCII characters."""

    launch_template_name: str = Field(alias="LaunchTemplateName")
    """A name for the launch template."""

    version_description: Optional[str] = Field(default=UNSET, alias="VersionDescription")
    """A description for the first version of the launch template."""

    launch_template_data: RequestLaunchTemplateData = Field(alias="LaunchTemplateData")
    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags to apply to the launch template on creation. To tag the launch template, the resource type must be
    launch-template. To specify the tags for the resources that are created when an instance is launched, you must use
    the TagSpecifications parameter in the launch template data structure."""


class ActionCreateLaunchTemplateRequestDict(TypedDict):
    action: Literal["CreateLaunchTemplate"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    launch_template_name: str
    version_description: NotRequired[str]
    launch_template_data: RequestLaunchTemplateDataDict
    operator: NotRequired[OperatorRequestDict]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
