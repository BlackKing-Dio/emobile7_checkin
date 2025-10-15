from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

# 公钥字符串
public_key_pem = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAlW4+EXFsNuonlrWykUQFII30ElWMMUKoOnCdPl2X7oLeojV7I7Zn4Pps+qKST4TapACi+qkcjKZer5iBs55jlphtpWBV4avQWFVzAUteW2P4nThWs6UycJ8xBXzchnbiD/cPyN8wzDw/+g9d/8drIg/MmUVDloKA0DFFuWWB52HjSZ4IX0lGVi6+DQrj26UyBXI4vY0Sj+rzRPsUcSS1xJuY89VYISlShJZqfBh+2x880XR5NyEt3mC45fL9OD29iII3fx+udyGe4aCntDAqBbiq+WNMgE97YoeQfwQLUOTrqeFH1SagoStGOYnikd7+m/3TVgnMRql+c6wz6YMcUQIDAQAB
-----END PUBLIC KEY-----"""

# 加密后的字符串
encrypted_data_b64 = "GLBW4mVCQ2qO4cIowbaYg3r5GclSFyAgHZ6OVIzDmhsS9rukMyViqJvgewAwDNpZwWeWrGtk5L3VlyZp1qyS+vM11qcXzV1MPAc/UseAmtRKeRM94ckRb70ZJKck0uvvEpZs8KjJwIT9qkgy0Ij2lUpILC+aj2/ekn5/h7NY+5BDfDfgrj8p53JRTomsMCSSYMYom8NIv/8ZMtxBiksBPEWIvmCUZOyXQLK8bgwMRr0NTAe4qaxJC5ZJ5auN/UvbaTcJpvVbajAi3VJUnXLdNj3vAbpX4BGEfF3pMOclMJK42VBr84+CTDIWTeIl27AGsJtYmO94cYOrzZgzNoczXg=="

# 解码Base64
encrypted_data = base64.b64decode(encrypted_data_b64)

# 加载公钥
public_key = RSA.import_key(public_key_pem)

# 创建PKCS1_OAEP对象
cipher_rsa = PKCS1_OAEP.new(public_key)

# 尝试解密
try:
    decrypted_data = cipher_rsa.decrypt(encrypted_data)
    print("解密后的数据:", decrypted_data.decode('utf-8'))
except Exception as e:
    print("解密失败:", e)