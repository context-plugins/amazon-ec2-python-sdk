from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableInstanceSqlHaStandbyDetectionsRequest(SdkBaseModel):
    instance_ids: list[str] = Field(alias="InstanceIds")
    """The IDs of the instances to enable for SQL Server High Availability standby detection monitoring."""

    sql_server_credentials: Optional[str] = Field(default=UNSET, alias="SqlServerCredentials")
    """The ARN of the Secrets Manager secret containing the SQL Server access credentials. The specified secret must
    contain valid SQL Server credentials for the specified instances. If not specified, deafult local user credentials
    will be used by the Amazon Web Services Systems Manager agent. To enable instances with different credentials, you
    must make separate requests."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class EnableInstanceSqlHaStandbyDetectionsRequestDict(TypedDict):
    instance_ids: list[str]
    sql_server_credentials: NotRequired[str]
    dry_run: NotRequired[bool]
