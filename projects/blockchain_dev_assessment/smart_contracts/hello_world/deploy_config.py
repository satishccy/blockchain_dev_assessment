from dataclasses import dataclass

import logging

import algokit_utils

from smart_contracts.artifacts.hello_world.hello_world_client import (
        HelloArgs,
        HelloWorldClient,
        HelloWorldFactory,
    )

logger = logging.getLogger(__name__)

@dataclass
class CallResult:
    response: str
    transaction_id: str

def call_hello(app_client: HelloWorldClient, name: str) -> CallResult:
    response = app_client.send.hello(
        args=HelloArgs(name=name),
        send_params=algokit_utils.SendParams(populate_app_call_resources=True),
    )
    return CallResult(
        response=response.abi_return,
        transaction_id=response.tx_id,
    )

def call_get_last_greeting(app_client: HelloWorldClient) -> CallResult | None:
    try:
        last_greeting = app_client.send.get_last_greeting(
            send_params=algokit_utils.SendParams(populate_app_call_resources=True),
        )
        return CallResult(
            response=last_greeting.abi_return,
            transaction_id=last_greeting.tx_id,
        )
    except Exception as e:
        return None

# define deployment behaviour based on supplied app spec
def deploy() -> None:

    algorand = algokit_utils.AlgorandClient.from_environment()
    deployer_ = algorand.account.from_environment("DEPLOYER")

    factory = algorand.client.get_typed_app_factory(
        HelloWorldFactory, default_sender=deployer_.address
    )

    app_client, result = factory.deploy(
        on_update=algokit_utils.OnUpdate.AppendApp,
        on_schema_break=algokit_utils.OnSchemaBreak.AppendApp,
    )

    if result.operation_performed in [
        algokit_utils.OperationPerformed.Create,
        algokit_utils.OperationPerformed.Replace,
    ]:
        algorand.send.payment(
            algokit_utils.PaymentParams(
                amount=algokit_utils.AlgoAmount(algo=1),
                sender=deployer_.address,
                receiver=app_client.app_address,
            )
        )

    
    last_greeting = call_get_last_greeting(app_client)
    logger.info(f"Last greeting on {app_client.app_name} ({app_client.app_id}) is: {last_greeting.response if last_greeting else 'None'}")
    logger.info(f"========================================\n")

    name = "Satish"
    greeting = call_hello(app_client, name)
    logger.info(f"Called hello on {app_client.app_name} ({app_client.app_id}) with name={name}, received: {greeting.response}")
    logger.info(f"Transaction ID: {greeting.transaction_id}")

    last_greeting = call_get_last_greeting(app_client)
    logger.info(f"Last greeting on {app_client.app_name} ({app_client.app_id}) is: {last_greeting.response if last_greeting else 'None'}")
    logger.info(f"========================================\n")

    name = "John"
    greeting = call_hello(app_client, name)
    logger.info(f"Called hello on {app_client.app_name} ({app_client.app_id}) with name={name}, received: {greeting.response}")
    logger.info(f"Transaction ID: {greeting.transaction_id}")

    last_greeting = call_get_last_greeting(app_client)
    logger.info(f"Last greeting on {app_client.app_name} ({app_client.app_id}) is: {last_greeting.response if last_greeting else 'None'}")
    logger.info(f"========================================\n")