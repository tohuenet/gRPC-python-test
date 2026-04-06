import grpc
import logging

import helloworld_pb2
import helloworld_pb2_grpc

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

def run():

    logger.info("Connecting to gRPC server...")

    channel = grpc.insecure_channel(
        "localhost:50051"
    )

    stub = helloworld_pb2_grpc.GreeterStub(channel)

    name = "Cuong"

    logger.info(
        f"Sending request name={name}"
    )

    response = stub.SayHello(
        helloworld_pb2.HelloRequest(
            name=name
        )
    )

    logger.info(
        f"Received response={response.message}"
    )

if __name__ == "__main__":
    run()
