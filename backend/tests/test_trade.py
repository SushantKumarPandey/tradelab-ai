from decimal import Decimal
from app.services.trade_service import buy
# unit test placeholder for trade logic with DB fixture later
def test_decimal_cost(): assert Decimal('0.1')*Decimal('80000')==Decimal('8000.0')
