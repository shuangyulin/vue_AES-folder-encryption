# coding:utf-8
import hashlib
import base64
from Crypto.Cipher import DES,AES
from Crypto.Util.Padding import pad,unpad

class Common(object):

    def md5(self, pwd):
        md5 = hashlib.md5()
        md5.update(pwd.encode())
        return md5.hexdigest()

    def aesEncode(self,pwd):
        cipher = AES.new(b'1234567890123456', AES.MODE_CBC, b'abcdefghijklmnop')
        padded_data = pad(pwd.encode(), AES.block_size)
        encrypted_data = cipher.encrypt(padded_data)
        # 对加密后的数据进行base64编码
        return base64.b64encode(encrypted_data).decode('utf-8')

    def aesDecode(self,data_code):
        cipher = AES.new(b'1234567890123456', AES.MODE_CBC, b'abcdefghijklmnop')
        encrypted_data = base64.b64decode(data_code)
        decrypted_data = cipher.decrypt(encrypted_data)
        # 去除填充并解码
        return unpad(decrypted_data, AES.block_size).decode('utf-8')


