import base64
import rsa
from datetime import datetime
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5
from base64 import b64decode
from base64 import b64encode
s = 'huangjinfeng'
public_key = 'MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAig/sWZbAxbODR8CESEvw0qzbvLbVet44lNIM7LjZjThm3O9Rzg0fE0EMbKhHweTZ+ReTRV5hxjORht4eX3nCKhYF1wb8EyJgr4/OT3++aMwR2Zeh7P51fTuIaIKxQxd4xh2J9u51xjQc2e5q8RuRqs00uO0i6fel/NW2eF2akbIRvrkF8wEThDIrrcZ64XM/cKu3FabpjI2kyDnKY/kYFtxqMTbgU0yDZBZgLliee/OMi4YVtBO1SBk1Fl6PxfmYLXQNRM9Vy0uno+r1uG/E9p+za+hs92BOxosgCg833kmIG4NFO7VBg64vizYX5fChB7cYaupQhtu+qJJ7sNqmmwIDAQAB'
public_key = "-----BEGIN RSA PUBLIC KEY-----\n" + public_key + "\n-----END RSA PUBLIC KEY-----"

cipher = PKCS1_v1_5.new(RSA.importKey(public_key))
cipher_text = base64.b64encode(cipher.encrypt(s.encode())).decode()
# plaintext = cipher.decrypt(b64decode(s), "Error while decrypting")
print(cipher_text)
