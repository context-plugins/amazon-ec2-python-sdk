from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudWatchLogOptions(SdkBaseModel):
    log_enabled: Optional[bool] = Field(default=UNSET, alias="LogEnabled")
    """Status of VPN tunnel logging feature. Default value is False. Valid values: True | False"""

    log_group_arn: Optional[str] = Field(default=UNSET, alias="LogGroupArn")
    """The Amazon Resource Name (ARN) of the CloudWatch log group to send logs to."""

    log_output_format: Optional[str] = Field(default=UNSET, alias="LogOutputFormat")
    """Configured log format. Default format is json. Valid values: json | text"""

    bgp_log_enabled: Optional[bool] = Field(default=UNSET, alias="BgpLogEnabled")
    """Indicates whether Border Gateway Protocol (BGP) logging is enabled for the VPN connection. Default value is
    False. Valid values: True | False"""

    bgp_log_group_arn: Optional[str] = Field(default=UNSET, alias="BgpLogGroupArn")
    """The Amazon Resource Name (ARN) of the CloudWatch log group for BGP logs."""

    bgp_log_output_format: Optional[str] = Field(default=UNSET, alias="BgpLogOutputFormat")
    """The output format for BGP logs sent to CloudWatch. Default format is json. Valid values: json | text"""


class CloudWatchLogOptionsDict(TypedDict):
    log_enabled: NotRequired[bool]
    log_group_arn: NotRequired[str]
    log_output_format: NotRequired[str]
    bgp_log_enabled: NotRequired[bool]
    bgp_log_group_arn: NotRequired[str]
    bgp_log_output_format: NotRequired[str]
