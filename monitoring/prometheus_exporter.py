from prometheus_client import start_http_server, Counter, Gauge, Histogram
import time
import random

# ==========================================
#           M E T R I C S (≥ 10)
# ==========================================

REQUEST_COUNT = Counter("model_request_count_total", "Total prediction requests")
REQUEST_ERRORS = Counter("model_request_errors_total", "Total prediction errors")
REQUEST_DURATION = Histogram("model_request_duration_seconds", "Prediction latency in seconds")

MODEL_UP = Gauge("model_up", "Model availability status (1=UP,0=DOWN)")
MODEL_VERSION = Gauge("model_version_info", "Model version", ["version"])
LAST_PREDICTION_VALUE = Gauge("model_last_prediction_value", "Latest model prediction output")

AVERAGE_LATENCY = Gauge("model_average_latency_seconds", "Average latency of predictions")
SUCCESS_RATE = Gauge("model_success_rate", "Success rate of predictions")
FAILED_RATE = Gauge("model_failed_rate", "Failed prediction rate")
SUM_PREDICTION_VALUE = Counter("model_prediction_value_sum", "Cumulative sum of prediction outputs")

# ==========================================
#           SIMULASI DATA
# ==========================================

MODEL_UP.set(1)
MODEL_VERSION.labels(version="v1.0.0").set(1)

latency_list = []
success_total = 0
error_total = 0

if __name__ == "__main__":
    print("Prometheus exporter running at http://localhost:8010/metrics")
    start_http_server(8010)

    while True:
        time.sleep(3)

        REQUEST_COUNT.inc()

        latency = random.uniform(0.01, 0.2)
        REQUEST_DURATION.observe(latency)
        latency_list.append(latency)
        AVERAGE_LATENCY.set(sum(latency_list) / len(latency_list))

        if random.random() < 0.15:
            REQUEST_ERRORS.inc()
            error_total += 1
            LAST_PREDICTION_VALUE.set(-1)
        else:
            value = random.uniform(0, 100)
            LAST_PREDICTION_VALUE.set(value)
            SUM_PREDICTION_VALUE.inc(value)
            success_total += 1

        if success_total + error_total > 0:
            SUCCESS_RATE.set(success_total / (success_total + error_total))
            FAILED_RATE.set(error_total / (success_total + error_total))
