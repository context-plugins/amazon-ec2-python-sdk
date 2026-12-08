<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImageUsageReportApi — operations

Accessor: `client.image_usage_report_api` · Source: `amazon_ec2/apis/image_usage_report_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.image_usage_report_api.create_image_usage_report

- **Route**: `POST /?Action=CreateImageUsageReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_image_usage_report(body: ActionCreateImageUsageReportRequest | ActionCreateImageUsageReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionCreateImageUsageReportRequest` | `amazon_ec2/models/action_create_image_usage_report_request.py` |
| `ActionCreateImageUsageReportRequestDict` | `amazon_ec2/models/action_create_image_usage_report_request.py` |

### client.image_usage_report_api.delete_image_usage_report

- **Route**: `POST /?Action=DeleteImageUsageReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_image_usage_report(body: ActionDeleteImageUsageReportRequest | ActionDeleteImageUsageReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDeleteImageUsageReportRequest` | `amazon_ec2/models/action_delete_image_usage_report_request.py` |
| `ActionDeleteImageUsageReportRequestDict` | `amazon_ec2/models/action_delete_image_usage_report_request.py` |

### client.image_usage_report_api.describe_image_usage_reports

- **Route**: `POST /?Action=DescribeImageUsageReports`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_image_usage_reports(body: ActionDescribeImageUsageReportsRequest | ActionDescribeImageUsageReportsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeImageUsageReportsRequest` | `amazon_ec2/models/action_describe_image_usage_reports_request.py` |
| `ActionDescribeImageUsageReportsRequestDict` | `amazon_ec2/models/action_describe_image_usage_reports_request.py` |

