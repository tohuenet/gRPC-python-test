import logging
from concurrent import futures
import grpc
import time

import helloworld_pb2
import helloworld_pb2_grpc

# =========================
# Logging Config
# =========================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

# =========================
# gRPC Service
# =========================

class Greeter(helloworld_pb2_grpc.GreeterServicer):

    def SayHello(self, request, context):

        client_ip = context.peer()

        logger.info(
            f"[REQUEST] From={client_ip} "
            f"Method=SayHello "
            f"Name={request.name}"
        )

        try:
            response_message = f"Hello {request.name}"

            logger.info(
                f"[RESPONSE] To={client_ip} "
                f"Message={response_message}"
            )

            return helloworld_pb2.HelloReply(
                message=response_message
            )

        except Exception as e:

            logger.error(
                f"[ERROR] From={client_ip} "
                f"Error={str(e)}"
            )

            raise e


# =========================
# Server Bootstrap
# =========================

def serve():

    logger.info("Starting gRPC server...")

    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    helloworld_pb2_grpc.add_GreeterServicer_to_server(
        Greeter(),
        server
    )

    port = "50051"

    server.add_insecure_port(f"[::]:{port}")

    server.start()

    logger.info(
        f"gRPC server running on port {port}"
    )

    try:
        while True:
            time.sleep(86400)

    except KeyboardInterrupt:

        logger.info("Stopping gRPC server...")

        server.stop(0)


if __name__ == "__main__":
    serve()
