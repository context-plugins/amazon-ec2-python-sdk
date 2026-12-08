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
from ..models.action_describe_spot_instance_requests_request import (
    ActionDescribeSpotInstanceRequestsRequest,
    ActionDescribeSpotInstanceRequestsRequestDict,
)
from ..models.action_request_spot_instances_request_amazon_elastic_compute_cloud_spot_instances_api import (
    ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi,
    ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict,
)
from ..server.server import Server


class SpotInstances:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SpotInstancesWithRawResponse(client, server, auth)

    def describe_spot_instance_requests(
        self,
        body: ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Spot Instance requests. You can use DescribeSpotInstanceRequests to find a running
        Spot Instance by examining the response. If the status of the Spot Instance is fulfilled, the instance ID
        appears in the response and contains the identifier of the instance. Alternatively, you can use
        DescribeInstances with a filter to look for instances where the instance lifecycle is spot. We recommend that
        you set MaxResults to a value between 5 and 1000 to limit the number of items returned. This paginates the
        output, which makes the list more manageable and returns the items faster. If the list of items exceeds your
        MaxResults value, then that number of items is returned along with a NextToken value that can be passed to a
        subsequent DescribeSpotInstanceRequests request to retrieve the remaining items. Spot Instance requests are
        deleted four hours after they are canceled and their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_spot_instance_requests(body, request_options=request_options))

    def request_spot_instances2(
        self,
        body: (
            ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
            | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Spot Instance request. For more information, see Work with Spot Instance in the Amazon EC2 User
        Guide. We strongly discourage using the RequestSpotInstances API because it is a legacy API with no planned
        investment. For options for requesting Spot Instances, see Which is the best Spot request method to use? in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.request_spot_instances2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SpotInstancesWithRawResponse:
        return self._with_raw_response


class AsyncSpotInstances:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSpotInstancesWithRawResponse(client, server, auth)

    async def describe_spot_instance_requests(
        self,
        body: ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified Spot Instance requests. You can use DescribeSpotInstanceRequests to find a running
        Spot Instance by examining the response. If the status of the Spot Instance is fulfilled, the instance ID
        appears in the response and contains the identifier of the instance. Alternatively, you can use
        DescribeInstances with a filter to look for instances where the instance lifecycle is spot. We recommend that
        you set MaxResults to a value between 5 and 1000 to limit the number of items returned. This paginates the
        output, which makes the list more manageable and returns the items faster. If the list of items exceeds your
        MaxResults value, then that number of items is returned along with a NextToken value that can be passed to a
        subsequent DescribeSpotInstanceRequests request to retrieve the remaining items. Spot Instance requests are
        deleted four hours after they are canceled and their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_spot_instance_requests(body, request_options=request_options)
        )

    async def request_spot_instances2(
        self,
        body: (
            ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
            | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a Spot Instance request. For more information, see Work with Spot Instance in the Amazon EC2 User
        Guide. We strongly discourage using the RequestSpotInstances API because it is a legacy API with no planned
        investment. For options for requesting Spot Instances, see Which is the best Spot request method to use? in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.request_spot_instances2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSpotInstancesWithRawResponse:
        return self._with_raw_response


class SpotInstancesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_spot_instance_requests(
        self,
        body: ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Spot Instance requests. You can use DescribeSpotInstanceRequests to find a running
        Spot Instance by examining the response. If the status of the Spot Instance is fulfilled, the instance ID
        appears in the response and contains the identifier of the instance. Alternatively, you can use
        DescribeInstances with a filter to look for instances where the instance lifecycle is spot. We recommend that
        you set MaxResults to a value between 5 and 1000 to limit the number of items returned. This paginates the
        output, which makes the list more manageable and returns the items faster. If the list of items exceeds your
        MaxResults value, then that number of items is returned along with a NextToken value that can be passed to a
        subsequent DescribeSpotInstanceRequests request to retrieve the remaining items. Spot Instance requests are
        deleted four hours after they are canceled and their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotInstanceRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def request_spot_instances2(
        self,
        body: (
            ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
            | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Spot Instance request. For more information, see Work with Spot Instance in the Amazon EC2 User
        Guide. We strongly discourage using the RequestSpotInstances API because it is a legacy API with no planned
        investment. For options for requesting Spot Instances, see Which is the best Spot request method to use? in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RequestSpotInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
                        | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSpotInstancesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_spot_instance_requests(
        self,
        body: ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified Spot Instance requests. You can use DescribeSpotInstanceRequests to find a running
        Spot Instance by examining the response. If the status of the Spot Instance is fulfilled, the instance ID
        appears in the response and contains the identifier of the instance. Alternatively, you can use
        DescribeInstances with a filter to look for instances where the instance lifecycle is spot. We recommend that
        you set MaxResults to a value between 5 and 1000 to limit the number of items returned. This paginates the
        output, which makes the list more manageable and returns the items faster. If the list of items exceeds your
        MaxResults value, then that number of items is returned along with a NextToken value that can be passed to a
        subsequent DescribeSpotInstanceRequests request to retrieve the remaining items. Spot Instance requests are
        deleted four hours after they are canceled and their instances are terminated.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeSpotInstanceRequests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def request_spot_instances2(
        self,
        body: (
            ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
            | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a Spot Instance request. For more information, see Work with Spot Instance in the Amazon EC2 User
        Guide. We strongly discourage using the RequestSpotInstances API because it is a legacy API with no planned
        investment. For options for requesting Spot Instances, see Which is the best Spot request method to use? in the
        Amazon EC2 User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RequestSpotInstances"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi
                        | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
