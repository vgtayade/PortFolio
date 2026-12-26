# Sample Bug Report

**Bug ID:** QA-DEMO-001  
**Title:** Cart total does not refresh after quantity is changed  
**Module:** E-commerce — Cart  
**Severity:** Major (example)  
**Priority:** High (example)  
**Environment:** Demo/staging environment; browser and build to be recorded during execution  

## Preconditions
A product is already added to the cart.

## Steps to reproduce
1. Open the cart.
2. Note the product subtotal and grand total.
3. Increase the product quantity.
4. Observe the displayed totals.

## Actual result
The quantity changes, but the subtotal/grand total continues to show the previous amount.

## Expected result
The subtotal, tax (if applicable), discount and grand total should recalculate based on the updated quantity.

## Evidence
Attach screenshot/video, request/response details and timestamp from the test run.

**Status:** Example only — not a real production defect.