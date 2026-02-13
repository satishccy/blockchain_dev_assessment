# Blockchain Developer Assessment

This project contains a modified smart contract using AlgoKit.

## Project Structure

- `projects/blockchain_dev_assessment/smart_contracts/hello_world/` - Contains the smart contract and deploy script
- `projects/blockchain_dev_assessment/smart_contracts/hello_world/contract.py` - The modified smart contract
- `projects/blockchain_dev_assessment/smart_contracts/hello_world/deploy_config.py` - The deploy script that calls the contract with the name "Satish"

## Smart Contract

The smart contract has been modified to store a name in a box and return a greeting message.

### Deploy Script

The deploy script calls the contract with the name "Satish" and stores it in the contract's box storage.

## Localnet Testing

### App Call Transaction

![App Call Transaction](images/app_call.png)

### Box Storage Data

![Box Storage](images/box.png)

### Deploy Output

![Deploy Output](images/deploy_config_output.png)

## Testnet Deployment

### Testnet App

- **App ID**: 755477889
- **Explorer**: [AlgoKit - Lora Testnet](https://lora.algokit.io/testnet/application/755477889)

### Testnet Transaction

- **Transaction ID**: LV422XG5PSSVPEMMD6IKXBPVMMFMLSUIQ7XVODS3QOYES7ZHRBJQ
- **Explorer**: [AlgoKit - Lora Testnet Transaction](https://lora.algokit.io/testnet/transaction/LV422XG5PSSVPEMMD6IKXBPVMMFMLSUIQ7XVODS3QOYES7ZHRBJQ)

