# Sample Test Cases — E-commerce Checkout

| ID | Scenario | Steps | Expected result |
|---|---|---|---|
| TC-001 | Add available product to cart | Open product; click Add to Cart | Product appears with correct name, price and quantity |
| TC-002 | Update cart quantity | Increase quantity from 1 to 2 | Quantity and subtotal update correctly |
| TC-003 | Apply valid discount | Enter a valid coupon and apply | Discount is applied and grand total recalculates |
| TC-004 | Apply invalid discount | Enter an invalid/expired coupon | Clear validation message; total remains unchanged |
| TC-005 | Checkout with missing address | Continue without required address | Checkout is blocked and required field is highlighted |
| TC-006 | Payment success | Complete payment using approved test method | Order confirmation is displayed and order is created |
| TC-007 | Payment failure | Simulate declined payment | Failure message shown; duplicate order is not created |
| TC-008 | Refresh after order confirmation | Refresh confirmation page | No duplicate order or payment is created |

Note: Illustrative practice scenarios. Execute only in an authorized test environment.