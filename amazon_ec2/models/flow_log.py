from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .destination_options_response import DestinationOptionsResponse, DestinationOptionsResponseDict
from .enums.log_destination_type_flow_log import LogDestinationTypeFlowLogOrStr
from .enums.traffic_type_flow_log import TrafficTypeFlowLogOrStr
from .tag_field_specification_response import TagFieldSpecificationResponse, TagFieldSpecificationResponseDict
from .tag_model import TagModel, TagModelDict


class FlowLog(SdkBaseModel):
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The date and time the flow log was created."""

    deliver_logs_error_message: Optional[str] = Field(default=UNSET, alias="DeliverLogsErrorMessage")
    """Information about the error that occurred. Rate limited indicates that CloudWatch Logs throttling has been
    applied for one or more network interfaces, or that you've reached the limit on the number of log groups that you
    can create. Access error indicates that the IAM role associated with the flow log does not have sufficient
    permissions to publish to CloudWatch Logs. Unknown error indicates an internal error."""

    deliver_logs_permission_arn: Optional[str] = Field(default=UNSET, alias="DeliverLogsPermissionArn")
    """The ARN of the IAM role allows the service to publish logs to CloudWatch Logs."""

    deliver_cross_account_role: Optional[str] = Field(default=UNSET, alias="DeliverCrossAccountRole")
    """The ARN of the IAM role that allows the service to publish flow logs across accounts."""

    deliver_logs_status: Optional[str] = Field(default=UNSET, alias="DeliverLogsStatus")
    """The status of the logs delivery (SUCCESS | FAILED)."""

    flow_log_id: Optional[str] = Field(default=UNSET, alias="FlowLogId")
    """The ID of the flow log."""

    flow_log_status: Optional[str] = Field(default=UNSET, alias="FlowLogStatus")
    """The status of the flow log (ACTIVE)."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The name of the flow log group."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource being monitored."""

    traffic_type: Optional[TrafficTypeFlowLogOrStr] = Field(default=UNSET, alias="TrafficType")
    """The type of traffic captured for the flow log."""

    log_destination_type: Optional[LogDestinationTypeFlowLogOrStr] = Field(default=UNSET, alias="LogDestinationType")
    """The type of destination for the flow log data."""

    log_destination: Optional[str] = Field(default=UNSET, alias="LogDestination")
    """The Amazon Resource Name (ARN) of the destination for the flow log data."""

    log_format: Optional[str] = Field(default=UNSET, alias="LogFormat")
    """The format of the flow log record."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the flow log."""

    max_aggregation_interval: Optional[int] = Field(default=UNSET, alias="MaxAggregationInterval")
    """The maximum interval of time, in seconds, during which a flow of packets is captured and aggregated into a flow
    log record. When a network interface is attached to a Nitro-based instance, the aggregation interval is always 60
    seconds (1 minute) or less, regardless of the specified value. Valid Values: 60 | 600"""

    destination_options: Optional[DestinationOptionsResponse] = Field(default=UNSET, alias="DestinationOptions")
    tag_field_specifications: Optional[list[TagFieldSpecificationResponse]] = Field(
        default=UNSET, alias="TagFieldSpecifications"
    )
    """The tag configuration associated with the Flow Logs Amazon EC2 Tags feature fields in your custom log format."""


class FlowLogDict(TypedDict):
    creation_time: NotRequired[RFC3339DateTime]
    deliver_logs_error_message: NotRequired[str]
    deliver_logs_permission_arn: NotRequired[str]
    deliver_cross_account_role: NotRequired[str]
    deliver_logs_status: NotRequired[str]
    flow_log_id: NotRequired[str]
    flow_log_status: NotRequired[str]
    log_group_name: NotRequired[str]
    resource_id: NotRequired[str]
    traffic_type: NotRequired[TrafficTypeFlowLogOrStr]
    log_destination_type: NotRequired[LogDestinationTypeFlowLogOrStr]
    log_destination: NotRequired[str]
    log_format: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    max_aggregation_interval: NotRequired[int]
    destination_options: NotRequired[DestinationOptionsResponseDict]
    tag_field_specifications: NotRequired[list[TagFieldSpecificationResponseDict]]
