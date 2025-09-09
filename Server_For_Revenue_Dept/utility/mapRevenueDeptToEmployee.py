from web3 import Web3
import os
import json

def mapRevenueDeptIdToEmployee(revenueDeptId, employeeId):
    # Đọc thông tin cấu hình từ file config.json
    with open("config.json", "r") as f:
        config = json.load(f)

    # Kết nối đến Ganache thông qua Web3
    ganache_url = config["Ganache_Url"]
    web3 = Web3(Web3.HTTPProvider(ganache_url))

    # Cấu hình địa chỉ mặc định cho giao dịch
    web3.eth.default_account = config["Address_Used_To_Deploy_Contract"]

    NETWORK_CHAIN_ID = str(config["NETWORK_CHAIN_ID"])

    # Đọc hợp đồng LandRegistry từ file JSON
    landRegistryContract = json.loads(
        open(os.getcwd() + "/../Smart_contracts/build/contracts/LandRegistry.json").read()
    )

    # Lấy ABI và địa chỉ hợp đồng từ các file đã biên dịch
    contract_abi = landRegistryContract["abi"]
    contract_address = landRegistryContract["networks"][NETWORK_CHAIN_ID]["address"]

    # Tạo đối tượng hợp đồng từ ABI và địa chỉ hợp đồng
    contract = web3.eth.contract(abi=contract_abi, address=contract_address)

    # Thực hiện giao dịch gọi hàm mapRevenueDeptIdToEmployee
    revenue_dept_id = revenueDeptId
    employee_address = employeeId  # Địa chỉ Ethereum của nhân viên

    txn_hash = contract.functions.mapRevenueDeptIdToEmployee(
        int(revenue_dept_id), employee_address
    ).transact({'from': config["Address_Used_To_Deploy_Contract"]})

    # Chờ đợi giao dịch được xác nhận và nhận receipt
    receipt = web3.eth.wait_for_transaction_receipt(txn_hash)

    # Kiểm tra kết quả giao dịch
    if receipt['status'] == 1:
        return True
    else:
        return False
