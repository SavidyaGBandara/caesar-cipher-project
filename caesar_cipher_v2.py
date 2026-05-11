#v2 - Improved Version

def caesar_cipher():
    normal_message=input("Enter the normal message: ")
    key=int(input("Enter the encryption key: "))
    encrypted_message=""
    
    for character in normal_message:
        if character.isupper():
            if ord(character)+key>ord("Z"):
                remainder=ord(character)+key-ord("Z")
                encrypted_message=encrypted_message+chr(ord("A")+remainder-1)
            else:
                encrypted_message=encrypted_message+chr(ord(character)+key)

        elif character.islower():
            if ord(character)+key>ord("z"):
                remainder=ord(character)+key-ord("z")
                encrypted_message=encrypted_message+chr(ord("a")+remainder-1)
            else:
                encrypted_message=encrypted_message+chr(ord(character)+key)

        else:
            encrypted_message=encrypted_message+character
    
    print("Encrypted Message:",encrypted_message)
        
caesar_cipher()
        