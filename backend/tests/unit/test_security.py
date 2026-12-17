from app.core.security import hash_password,verify_password
def test_hash(): assert verify_password('x',hash_password('x'))
