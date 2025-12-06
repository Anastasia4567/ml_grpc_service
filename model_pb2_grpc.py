
import grpc
import model_pb2 as model__pb2


class PredictionServiceStub(object):
    def __init__(self, channel):
        self.Health = channel.unary_unary(
                '/mlservice.v1.PredictionService/Health',
                request_serializer=model__pb2.HealthRequest.SerializeToString,
                response_deserializer=model__pb2.HealthResponse.FromString,
        )
        self.Predict = channel.unary_unary(
                '/mlservice.v1.PredictionService/Predict',
                request_serializer=model__pb2.PredictRequest.SerializeToString,
                response_deserializer=model__pb2.PredictResponse.FromString,
        )


class PredictionServiceServicer(object):
    def Health(self, request, context):
        raise NotImplementedError('Method not implemented!')

    def Predict(self, request, context):
        raise NotImplementedError('Method not implemented!')


def add_PredictionServiceServicer_to_server(servicer, server):
    rpc_method_handlers = {
            'Health': grpc.unary_unary_rpc_method_handler(
                    servicer.Health,
                    request_deserializer=model__pb2.HealthRequest.FromString,
                    response_serializer=model__pb2.HealthResponse.SerializeToString,
            ),
            'Predict': grpc.unary_unary_rpc_method_handler(
                    servicer.Predict,
                    request_deserializer=model__pb2.PredictRequest.FromString,
                    response_serializer=model__pb2.PredictResponse.SerializeToString,
            ),
    }
    generic_handler = grpc.method_handlers_generic_handler(
            'mlservice.v1.PredictionService', rpc_method_handlers)
    server.add_generic_rpc_handlers((generic_handler,))
