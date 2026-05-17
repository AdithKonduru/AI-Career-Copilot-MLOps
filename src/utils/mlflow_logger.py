import mlflow

mlflow.set_tracking_uri("http://127.0.0.1:5000")

mlflow.set_experiment("career-copilot")


def log_experiment():

    with mlflow.start_run():

        mlflow.log_param(
            "embedding_model",
            "MiniLM"
        )

        mlflow.log_metric(
            "response_time",
            1.8
        )