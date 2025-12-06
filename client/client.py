import os
import json

import grpc

import model_pb2
import model_pb2_grpc


# Адрес сервера (по умолчанию тот же порт, что и в Docker / локально)
SERVER_ADDRESS = os.getenv("SERVER_ADDRESS", "localhost:50051")


def call_health(stub: model_pb2_grpc.PredictionServiceStub):
    response = stub.Health(model_pb2.HealthRequest(), timeout=3.0)
    return {
        "status": response.status,
        "modelVersion": response.modelVersion,
    }


def call_predict(stub: model_pb2_grpc.PredictionServiceStub):
    # У нашей модели 4 признака → передаём 4 числа
    features = [0.5, 1.0, -0.7, 2.0]

    request = model_pb2.PredictRequest(features=features)
    response = stub.Predict(request, timeout=5.0)
    return {
        "prediction": response.prediction,
        "confidence": response.confidence,
        "modelVersion": response.modelVersion,
        "features": features,
    }


def main():
    print(f"[INFO] Connecting to {SERVER_ADDRESS} ...")
    with grpc.insecure_channel(SERVER_ADDRESS) as channel:
        stub = model_pb2_grpc.PredictionServiceStub(channel)

        print("[INFO] Calling /health ...")
        health = call_health(stub)
        print(json.dumps(health, indent=2, ensure_ascii=False))

        print("[INFO] Calling /predict ...")
        pred = call_predict(stub)
        print(json.dumps(pred, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
    

