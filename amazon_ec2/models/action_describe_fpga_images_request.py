from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeFpgaImagesRequest(SdkBaseModel):
    action: Literal["DescribeFpgaImages"] = Field(default="DescribeFpgaImages", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fpga_image_ids: Optional[list[str]] = Field(default=UNSET, alias="FpgaImageIds")
    """The AFI IDs."""

    owners: Optional[list[str]] = Field(default=UNSET, alias="Owners")
    """Filters the AFI by owner. Specify an Amazon Web Services account ID, self (owner is the sender of the request),
    or an Amazon Web Services owner alias (valid values are amazon | aws-marketplace)."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. create-time - The creation time of the AFI. fpga-image-id - The FPGA image identifier (AFI ID).
    fpga-image-global-id - The global FPGA image identifier (AGFI ID). name - The name of the AFI. owner-id - The Amazon
    Web Services account ID of the AFI owner. product-code - The product code. shell-version - The version of the Amazon
    Web Services Shell that was used to create the bitstream. state - The state of the AFI (pending | failed | available
    | unavailable). tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter
    name and the tag value as"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call."""


class ActionDescribeFpgaImagesRequestDict(TypedDict):
    action: Literal["DescribeFpgaImages"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    fpga_image_ids: NotRequired[list[str]]
    owners: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
