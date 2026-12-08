from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_describe_availability_zones_request import (
    ActionDescribeAvailabilityZonesRequest,
    ActionDescribeAvailabilityZonesRequestDict,
)
from ..models.action_describe_regions_request import ActionDescribeRegionsRequest, ActionDescribeRegionsRequestDict
from ..server.server import Server


class Regions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegionsWithRawResponse(client, server, auth)

    def describe_availability_zones2(
        self,
        body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Availability Zones, Local Zones, and Wavelength Zones that are available to you. For more
        information about Availability Zones, Local Zones, and Wavelength Zones, see Regions and zones in the Amazon EC2
        User Guide. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_availability_zones2(body, request_options=request_options))

    def describe_regions(
        self,
        body: ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Regions that are enabled for your account, or all Regions. For a list of the Regions supported
        by Amazon EC2, see Amazon EC2 service endpoints. For information about enabling and disabling Regions for your
        account, see Specify which Amazon Web Services Regions your account can use in the Amazon Web Services Account
        Management Reference Guide. The order of the elements in the response, including those within nested structures,
        might vary. Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_regions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> RegionsWithRawResponse:
        return self._with_raw_response


class AsyncRegions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegionsWithRawResponse(client, server, auth)

    async def describe_availability_zones2(
        self,
        body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Availability Zones, Local Zones, and Wavelength Zones that are available to you. For more
        information about Availability Zones, Local Zones, and Wavelength Zones, see Regions and zones in the Amazon EC2
        User Guide. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_availability_zones2(body, request_options=request_options))

    async def describe_regions(
        self,
        body: ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Regions that are enabled for your account, or all Regions. For a list of the Regions supported
        by Amazon EC2, see Amazon EC2 service endpoints. For information about enabling and disabling Regions for your
        account, see Specify which Amazon Web Services Regions your account can use in the Amazon Web Services Account
        Management Reference Guide. The order of the elements in the response, including those within nested structures,
        might vary. Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_regions(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRegionsWithRawResponse:
        return self._with_raw_response


class RegionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_availability_zones2(
        self,
        body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Availability Zones, Local Zones, and Wavelength Zones that are available to you. For more
        information about Availability Zones, Local Zones, and Wavelength Zones, see Regions and zones in the Amazon EC2
        User Guide. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAvailabilityZones"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_regions(
        self,
        body: ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Regions that are enabled for your account, or all Regions. For a list of the Regions supported
        by Amazon EC2, see Amazon EC2 service endpoints. For information about enabling and disabling Regions for your
        account, see Specify which Amazon Web Services Regions your account can use in the Amazon Web Services Account
        Management Reference Guide. The order of the elements in the response, including those within nested structures,
        might vary. Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRegions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncRegionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_availability_zones2(
        self,
        body: ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Availability Zones, Local Zones, and Wavelength Zones that are available to you. For more
        information about Availability Zones, Local Zones, and Wavelength Zones, see Regions and zones in the Amazon EC2
        User Guide. The order of the elements in the response, including those within nested structures, might vary.
        Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeAvailabilityZones"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeAvailabilityZonesRequest | ActionDescribeAvailabilityZonesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_regions(
        self,
        body: ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Regions that are enabled for your account, or all Regions. For a list of the Regions supported
        by Amazon EC2, see Amazon EC2 service endpoints. For information about enabling and disabling Regions for your
        account, see Specify which Amazon Web Services Regions your account can use in the Amazon Web Services Account
        Management Reference Guide. The order of the elements in the response, including those within nested structures,
        might vary. Applications should not assume the elements appear in a particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeRegions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeRegionsRequest | ActionDescribeRegionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
