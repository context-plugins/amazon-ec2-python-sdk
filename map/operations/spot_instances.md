<!-- Generated file — do not edit; regenerated with the SDK. -->

# SpotInstances — operations

Accessor: `client.spot_instances` · Source: `amazon_ec2/apis/spot_instances.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.spot_instances.describe_spot_instance_requests

- **Route**: `POST /?Action=DescribeSpotInstanceRequests`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_spot_instance_requests(body: ActionDescribeSpotInstanceRequestsRequest | ActionDescribeSpotInstanceRequestsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeSpotInstanceRequestsRequest` | `amazon_ec2/models/action_describe_spot_instance_requests_request.py` |
| `ActionDescribeSpotInstanceRequestsRequestDict` | `amazon_ec2/models/action_describe_spot_instance_requests_request.py` |

### client.spot_instances.request_spot_instances2

- **Route**: `POST /?Action=RequestSpotInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def request_spot_instances2(body: ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi | ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi` | `amazon_ec2/models/action_request_spot_instances_request_amazon_elastic_compute_cloud_spot_instances_api.py` |
| `ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict` | `amazon_ec2/models/action_request_spot_instances_request_amazon_elastic_compute_cloud_spot_instances_api.py` |

