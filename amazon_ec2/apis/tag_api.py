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
from ..models.action_create_tags_request import ActionCreateTagsRequest, ActionCreateTagsRequestDict
from ..models.action_delete_tags_request import ActionDeleteTagsRequest, ActionDeleteTagsRequestDict
from ..models.action_describe_tags_request import ActionDescribeTagsRequest, ActionDescribeTagsRequestDict
from ..server.server import Server


class TagApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagApiWithRawResponse(client, server, auth)

    def create_tags(
        self,
        body: ActionCreateTagsRequest | ActionCreateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or overwrites only the specified tags for the specified Amazon EC2 resource or resources. When you
        specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique per resource. For more information
        about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute Cloud User Guide. For more
        information about creating IAM policies that control users' access to resources based on tags, see Supported
        resource-level permissions for Amazon EC2 API actions in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_tags(body, request_options=request_options))

    def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified set of tags from the specified set of resources. To list the current tags, use
        DescribeTags. For more information about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute
        Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_tags(body, request_options=request_options))

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified tags for your EC2 resources. For more information about tags, see Tag your Amazon EC2
        resources in the Amazon Elastic Compute Cloud User Guide. We strongly recommend using only paginated requests.
        Unpaginated requests are susceptible to throttling and timeouts. The order of the elements in the response,
        including those within nested structures, might vary. Applications should not assume the elements appear in a
        particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_tags(body, request_options=request_options))

    @property
    def with_raw_response(self) -> TagApiWithRawResponse:
        return self._with_raw_response


class AsyncTagApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagApiWithRawResponse(client, server, auth)

    async def create_tags(
        self,
        body: ActionCreateTagsRequest | ActionCreateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or overwrites only the specified tags for the specified Amazon EC2 resource or resources. When you
        specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique per resource. For more information
        about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute Cloud User Guide. For more
        information about creating IAM policies that control users' access to resources based on tags, see Supported
        resource-level permissions for Amazon EC2 API actions in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_tags(body, request_options=request_options))

    async def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified set of tags from the specified set of resources. To list the current tags, use
        DescribeTags. For more information about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute
        Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_tags(body, request_options=request_options))

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified tags for your EC2 resources. For more information about tags, see Tag your Amazon EC2
        resources in the Amazon Elastic Compute Cloud User Guide. We strongly recommend using only paginated requests.
        Unpaginated requests are susceptible to throttling and timeouts. The order of the elements in the response,
        including those within nested structures, might vary. Applications should not assume the elements appear in a
        particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_tags(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagApiWithRawResponse:
        return self._with_raw_response


class TagApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_tags(
        self,
        body: ActionCreateTagsRequest | ActionCreateTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds or overwrites only the specified tags for the specified Amazon EC2 resource or resources. When you
        specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique per resource. For more information
        about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute Cloud User Guide. For more
        information about creating IAM policies that control users' access to resources based on tags, see Supported
        resource-level permissions for Amazon EC2 API actions in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTagsRequest | ActionCreateTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified set of tags from the specified set of resources. To list the current tags, use
        DescribeTags. For more information about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute
        Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTagsRequest | ActionDeleteTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified tags for your EC2 resources. For more information about tags, see Tag your Amazon EC2
        resources in the Amazon Elastic Compute Cloud User Guide. We strongly recommend using only paginated requests.
        Unpaginated requests are susceptible to throttling and timeouts. The order of the elements in the response,
        including those within nested structures, might vary. Applications should not assume the elements appear in a
        particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncTagApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_tags(
        self,
        body: ActionCreateTagsRequest | ActionCreateTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Adds or overwrites only the specified tags for the specified Amazon EC2 resource or resources. When you
        specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50
        tags. Each tag consists of a key and optional value. Tag keys must be unique per resource. For more information
        about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute Cloud User Guide. For more
        information about creating IAM policies that control users' access to resources based on tags, see Supported
        resource-level permissions for Amazon EC2 API actions in the Amazon Elastic Compute Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateTagsRequest | ActionCreateTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_tags(
        self,
        body: ActionDeleteTagsRequest | ActionDeleteTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified set of tags from the specified set of resources. To list the current tags, use
        DescribeTags. For more information about tags, see Tag your Amazon EC2 resources in the Amazon Elastic Compute
        Cloud User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteTagsRequest | ActionDeleteTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_tags(
        self,
        body: ActionDescribeTagsRequest | ActionDescribeTagsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified tags for your EC2 resources. For more information about tags, see Tag your Amazon EC2
        resources in the Amazon Elastic Compute Cloud User Guide. We strongly recommend using only paginated requests.
        Unpaginated requests are susceptible to throttling and timeouts. The order of the elements in the response,
        including those within nested structures, might vary. Applications should not assume the elements appear in a
        particular order.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeTags"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeTagsRequest | ActionDescribeTagsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
