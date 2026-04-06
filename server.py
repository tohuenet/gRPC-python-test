from concurrent import futures
import grpc
import logging

import helloworld_pb2
import helloworld_pb2_grpc

# 🔥 thêm dòng này
from grpc_reflection.v1alpha import reflection


# =========================
# Logging
# =========================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


# =========================
# Service
# =========================

class Greeter(
    helloworld_pb2_grpc.GreeterServicer
):

    def SayHello(self, request, context):

        client_ip = context.peer()

        logger.info(
            f"[REQUEST] from={client_ip} "
            f"name={request.name}"
        )

        response_message = f"Hello {request.name}"

        logger.info(
            f"[RESPONSE] message={response_message}"
        )

        return helloworld_pb2.HelloReply(
            message=response_message
        )


# =========================
# Server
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

    # 🔥 enable reflection

    SERVICE_NAMES = (
        helloworld_pb2.DESCRIPTOR.services_by_name[
            "Greeter"
        ].full_name,
        reflection.SERVICE_NAME,
    )

    reflection.enable_server_reflection(
        SERVICE_NAMES,
        server
    )

    server.add_insecure_port("[::]:50051")

    server.start()

    logger.info(
        "gRPC server running on port 50051"
    )

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
