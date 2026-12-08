from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class ActionCreateTransitGatewayPolicyTableRequest(SdkBaseModel):
    action: Literal["CreateTransitGatewayPolicyTable"] = Field(
        default="CreateTransitGatewayPolicyTable", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_id: str = Field(alias="TransitGatewayId")
    """The ID of the transit gateway used for the policy table."""

    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags specification for the transit gateway policy table created during the request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateTransitGatewayPolicyTableRequestDict(TypedDict):
    action: Literal["CreateTransitGatewayPolicyTable"]
    version: Literal["2016-11-15"]
    transit_gateway_id: str
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
    dry_run: NotRequired[bool]
