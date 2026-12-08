from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .integrate_services import IntegrateServices, IntegrateServicesDict


class GetFlowLogsIntegrationTemplateRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    flow_log_id: str = Field(alias="FlowLogId")
    """The ID of the flow log."""

    config_delivery_s3_destination_arn: str = Field(alias="ConfigDeliveryS3DestinationArn")
    """To store the CloudFormation template in Amazon S3, specify the location in Amazon S3."""

    integrate_services: IntegrateServices = Field(alias="IntegrateServices")


class GetFlowLogsIntegrationTemplateRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    flow_log_id: str
    config_delivery_s3_destination_arn: str
    integrate_services: IntegrateServicesDict
