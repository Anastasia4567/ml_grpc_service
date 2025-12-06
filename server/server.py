import os
import pickle
from concurrent import futures

import grpc

import model_pb2
import model_pb2_grpc



MODEL_PATH = os.getenv("MODEL_PATH", "/app/models/model.pkl")
MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")
PORT = os.getenv("PORT", "50051")


class PredictionService(model_pb2_grpc.PredictionServiceServicer):
    def __init__(self):
       
        self.model = None
        if os.path.exists(MODEL_PATH):
            try:
                with open(MODEL_PATH, "rb") as f:
                    self.model = pickle.load(f)
                print(f"[INFO] Model loaded from {MODEL_PATH}")
            except Exception as e:
                print(f"[WARN] Failed to load model from {MODEL_PATH}: {e}")
        else:
            print(f"[WARN] Model file not found at {MODEL_PATH}, using stub logic")

    def Health(self, request, context):
      
        return model_pb2.HealthResponse(
            status="ok",
            modelVersion=MODEL_VERSION,
        )

    def Predict(self, request, context):
       
        features = list(request.features)

        if self.model is not None:
            try:

                pred = "1"
                conf = 0.9
            except Exception as e:
                context.set_details(f"Model inference error: {e}")
                context.set_code(grpc.StatusCode.INTERNAL)
                return model_pb2.PredictResponse()
        else:
            pred = "1"
            conf = 0.9

        return model_pb2.PredictResponse(
            prediction=str(pred),
            confidence=float(conf),
            modelVersion=MODEL_VERSION,
        )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    model_pb2_grpc.add_PredictionServiceServicer_to_server(
        PredictionService(), server
    )
    server.add_insecure_port(f"[::]:{PORT}")
    server.start()
    print(f"[INFO] gRPC server is running on 0.0.0.0:{PORT}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
