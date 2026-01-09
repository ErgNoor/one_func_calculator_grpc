import grpc
from concurrent import futures
import math
from google.protobuf.json_format import MessageToDict
from calculator_pb2 import SqrtResponse
from calculator_pb2_grpc import SqrtCalculatorServicer, add_SqrtCalculatorServicer_to_server

class SqrtService(SqrtCalculatorServicer):
    def CalculateSqrt(self, request, context):
        dict_request = MessageToDict(request)
        num = dict_request.get('import')

        if num < 0:
            return SqrtResponse(error="Cannot calculate square root of a negative number")

        result = math.sqrt(num)
        return SqrtResponse(result=result)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=1))
    add_SqrtCalculatorServicer_to_server(SqrtService(), server)
    server.add_insecure_port('[::]:50051')
    print("Sqrt Server started on port 50051")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()