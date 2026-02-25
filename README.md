# Billing Service                                                                                                                                   

Backend service for commission calculations, pricing, and billing operations.

## Setup                                                                                                                                            
                                                                                                                                                    
```bash
pip install -r requirements.txt

Usage

from decimal import Decimal
from billing import calculate_commission, calculate_total

commission = calculate_commission(amount=Decimal("100.00"), rate=Decimal("15"))
total = calculate_total([
    {"price": "9.99", "quantity": 2},
    {"price": "24.50", "quantity": 1},
])
```

Running Tests

```pytest```
