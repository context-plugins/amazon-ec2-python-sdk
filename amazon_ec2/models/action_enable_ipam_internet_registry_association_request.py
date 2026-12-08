from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableIpamInternetRegistryAssociationRequest(SdkBaseModel):
    action: Literal["EnableIpamInternetRegistryAssociation"] = Field(
        default="EnableIpamInternetRegistryAssociation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_id: str = Field(alias="IpamInternetRegistryAssociationId")
    """The ID of the IPAM internet registry association to enable."""

    rpki_version: str = Field(alias="RpkiVersion")
    """The RPKI version to use from the Parent Response XML."""

    service_uri: str = Field(alias="ServiceUri")
    """The RPKI service URI for the publication point from the Parent Response XML."""

    child_handle: str = Field(alias="ChildHandle")
    """The child handle for the BPKI certificate hierarchy from the Parent Response XML."""

    parent_handle: str = Field(alias="ParentHandle")
    """The parent handle for the BPKI certificate hierarchy from the Parent Response XML."""

    parent_bpki_ta: str = Field(alias="ParentBpkiTa")
    """The parent BPKI Trust Anchor certificate in PEM format from the Parent Response XML."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the operation ignores the request, but does not return an error."""


class ActionEnableIpamInternetRegistryAssociationRequestDict(TypedDict):
    action: Literal["EnableIpamInternetRegistryAssociation"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_id: str
    rpki_version: str
    service_uri: str
    child_handle: str
    parent_handle: str
    parent_bpki_ta: str
    client_token: NotRequired[str]
