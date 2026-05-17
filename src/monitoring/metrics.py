from prometheus_client import Counter

REQUEST_COUNT = Counter(
    "request_count",
    "Total API Requests"
)

SUCCESS_COUNT = Counter(
    "success_count",
    "Successful Requests"
)

FAILED_COUNT = Counter(
    "failed_count",
    "Failed Requests"
)