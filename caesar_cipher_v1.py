#v1 - Basic Caesar Cipher

def encrypter():
    normal_message=input("Enter the normal message: ")
    key=int(input("Enter the encryption key: "))
    splitted_message=list(normal_message)
    encrypted_message=""
    for character in splitted_message:
        encrypted_message=encrypted_message+chr(ord(character)+key)
    print("Encrypted Message:", encrypted_message)

encrypter()