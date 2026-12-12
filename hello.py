from cryptography.hazmat.primitives.asymmetric import dh
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
# Generate 2048-bit DH parameters
import secrets
secret=secrets.SystemRandom()
parameters = dh.generate_parameters(
    generator=5,
    key_size=2048
)

# Extract public parameters
p = parameters.parameter_numbers().p
g = parameters.parameter_numbers().g
alice_private=secrets.randbelow(p-3)+2

bob_private=secrets.randbelow(p-3)+2
alice_public=pow(g,alice_private,p)
bob_public=pow(g,bob_private,p)
alice_shared=pow(bob_public,alice_private,p)
bob_shared=pow(alice_public,bob_private,p)
key=HKDF(
    algorithm=hashes.SHA256(),
    length=32,
    salt=secret.randbytes(16),
    info=b'AES-256-GCM key'
)
shared_bytes = alice_shared.to_bytes(
    length=(alice_shared.bit_length() + 7) // 8,
    byteorder="big"
)
aes=key.derive(shared_bytes)
print(aes)