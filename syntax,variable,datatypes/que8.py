#  Show why money should not use floats, and fix it.
from decimal import Decimal
print(0.1+0.2)
print(Decimal('0.1') + Decimal('0.2'))