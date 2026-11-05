import base64
testbytes = "72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf"
decimalBytes = bytes.fromhex(testbytes)
flag = base64.b64encode(decimalBytes)
print(flag)
