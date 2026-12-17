from app.core.security import hash_password, verify_password, create_token, decode_token
def test_password():
    h=hash_password('secret'); assert verify_password('secret',h); assert not verify_password('wrong',h)
def test_token(): assert decode_token(create_token(7))==7
