from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_options_request import DestinationOptionsRequest, DestinationOptionsRequestDict
from .enums.log_destination_type import LogDestinationTypeOrStr
from .enums.resource_type_amazon_elastic_compute_cloud_flow_log_api import (
    ResourceTypeAmazonElasticComputeCloudFlowLogApiOrStr,
)
from .enums.traffic_type import TrafficTypeOrStr
from .tag_field_specification_request import TagFieldSpecificationRequest, TagFieldSpecificationRequestDict
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class ActionCreateFlowLogsRequest(SdkBaseModel):
    action: Literal["CreateFlowLogs"] = Field(default="CreateFlowLogs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    deliver_logs_permission_arn: Optional[str] = Field(default=UNSET, alias="DeliverLogsPermissionArn")
    """The ARN of the IAM role that allows Amazon EC2 to publish flow logs to the log destination. This parameter is
    required if the destination type is cloud-watch-logs, or if the destination type is kinesis-data-firehose and the
    delivery stream and the resources to monitor are in different accounts."""

    deliver_cross_account_role: Optional[str] = Field(default=UNSET, alias="DeliverCrossAccountRole")
    """The ARN of the IAM role that allows Amazon EC2 to publish flow logs across accounts."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The name of a new or existing CloudWatch Logs log group where Amazon EC2 publishes your flow logs. This parameter
    is valid only if the destination type is cloud-watch-logs."""

    resource_ids: list[str] = Field(alias="ResourceIds")
    """The IDs of the resources to monitor. For example, if the resource type is VPC, specify the IDs of the VPCs.
    Constraints: Maximum of 25 for transit gateway resource types. Maximum of 300 for the other resource types."""

    resource_type: ResourceTypeAmazonElasticComputeCloudFlowLogApiOrStr = Field(alias="ResourceType")
    """The type of resource to monitor."""

    traffic_type: Optional[TrafficTypeOrStr] = Field(default=UNSET, alias="TrafficType")
    """The type of traffic to monitor (accepted traffic, rejected traffic, or all traffic). This parameter is not
    supported for transit gateway or Cloud WAN resource types. It is required for the other resource types."""

    log_destination_type: Optional[LogDestinationTypeOrStr] = Field(default=UNSET, alias="LogDestinationType")
    """The type of destination for the flow log data. Default: cloud-watch-logs"""

    log_destination: Optional[str] = Field(default=UNSET, alias="LogDestination")
    """The destination for the flow log data. The meaning of this parameter depends on the destination type. If the
    destination type is cloud-watch-logs, specify the ARN of a CloudWatch Logs log group. For example:
    arn:aws:logs:region:account_id:log-group:my_group Alternatively, use the LogGroupName parameter. If the destination
    type is s3, specify the ARN of an S3 bucket. For example: arn:aws:s3:::my_bucket/my_subfolder/ The subfolder is
    optional. Note that you can't use AWSLogs as a subfolder name. If the destination type is kinesis-data-firehose,
    specify the ARN of a Kinesis Data Firehose delivery"""

    log_format: Optional[str] = Field(default=UNSET, alias="LogFormat")
    """The fields to include in the flow log record. List the fields in the order in which they should appear. If you
    omit this parameter, the flow log is created using the default format. If you specify this parameter, you must
    include at least one field. For more information about the available fields, see Flow log records in the Amazon VPC
    User Guide, Transit Gateway Flow Log records in the Amazon Web Services Transit Gateway Guide, or Cloud WAN Flow Log
    records in the Amazon Web Services Cloud WAN User Guide. Specify the fields using the ${field-id} format, separated
    by spaces."""

    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags to apply to the flow logs."""

    max_aggregation_interval: Optional[int] = Field(default=UNSET, alias="MaxAggregationInterval")
    """The maximum interval of time during which a flow of packets is captured and aggregated into a flow log record.
    The possible values are 60 seconds (1 minute) or 600 seconds (10 minutes). This parameter must be 60 seconds for
    transit gateway and Cloud WAN resource types. When a network interface is attached to a Nitro-based instance, the
    aggregation interval is always 60 seconds or less, regardless of the value that you specify. Default: 600"""

    destination_options: Optional[DestinationOptionsRequest] = Field(default=UNSET, alias="DestinationOptions")
    tag_field_specifications: Optional[list[TagFieldSpecificationRequest]] = Field(
        default=UNSET, alias="TagFieldSpecifications"
    )
    """The tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format."""


class ActionCreateFlowLogsRequestDict(TypedDict):
    action: Literal["CreateFlowLogs"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    deliver_logs_permission_arn: NotRequired[str]
    deliver_cross_account_role: NotRequired[str]
    log_group_name: NotRequired[str]
    resource_ids: list[str]
    resource_type: ResourceTypeAmazonElasticComputeCloudFlowLogApiOrStr
    traffic_type: NotRequired[TrafficTypeOrStr]
    log_destination_type: NotRequired[LogDestinationTypeOrStr]
    log_destination: NotRequired[str]
    log_format: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
    max_aggregation_interval: NotRequired[int]
    destination_options: NotRequired[DestinationOptionsRequestDict]
    tag_field_specifications: NotRequired[list[TagFieldSpecificationRequestDict]]
