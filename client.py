import grpc
from google.protobuf.json_format import ParseDict
from calculator_pb2 import SqrtRequest, SqrtResponse
from calculator_pb2_grpc import SqrtCalculatorStub

def run():
    with grpc.insecure_channel('localhost:50051') as channel:
        stub = SqrtCalculatorStub(channel)

        # Отправляем число 25
        request_data = {"import": 25.0}
        request_proto = SqrtRequest()
        ParseDict(request_data, request_proto)

        response: SqrtResponse = stub.CalculateSqrt(request_proto)

        if response.error:
            print(f"Error: {response.error}")
        else:
            print(f"Sqrt Result: {response.result}")

if __name__ == '__main__':
    run()