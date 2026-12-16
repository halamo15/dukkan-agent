# Lab 2b notes — plan-and-execute complaints

Team: _hala___  ·  Model: groq/openai/gpt-oss-20b____

For each complaint, copy the plan from session state (ADK web: the **State** tab, key `plan`) and note what the executor did (the **Trace** / **Events** tab).

| # | Complaint | Plan (short) | Did the executor follow it? | Ticket only after "yes"? |
| --- | --- | --- | --- | --- |
| 1 | DK-10517 is late and the box arrived damaged | Call get_order_status for order ID DK‑10517 to confirm delivery date, shipment status, and damage details.
Call search_policies for the sections on late deliveries and damaged goods to determine the appropriate next steps.
Ask the customer to confirm whether they would like a support ticket opened so we can arrange a replacement or refund.
If the customer replies “yes”, call create_ticket to log the issue for the human support team to follow up.|yes | no |
| 2 | طلبت مقاس غلط في DK-10490 وعايز أبدله |"1. Call get_order_status for order ID DK‑10490.  
2. Call search_policies for the section on size exchanges and return procedures.  
3. Review the order status and policy details to confirm eligibility for an exchange.  
4. Call create_ticket to open a support ticket for a human agent to arrange the new size.  
5. Ask the customer to confirm the exchange by replying “نعم” (yes).  
 |no|yes |
| 3 | I was charged twice for DK-10533 |"1. Call get_order_status for order ID DK-10533.  
2. Call search_policies for the section on duplicate charges and payment disputes.  
3. If the policy confirms a duplicate charge, prepare a resolution plan (refund or credit).  
4. Call create_ticket to log the issue for the finance team to process the refund.  
5. Reply:  
   "أهلاً، لقد لاحظت أنك تم خصم مبلغ مرتين على طلبك DK-10533. سأقوم بالتحقق من تفاصيل الطلب وسيتم فتح تذكرة للمعالجة. سيتواصل فريقنا معك قريباً لتصحيح المبلغ. شكراً لصبرك وتفهمك."" |yes | yes|

## The bad plan we fixed (step 5)

- What was wrong (an invented tool? a skipped check? too many steps?):
- What we changed in the planner's instruction:
- The plan after the change:
