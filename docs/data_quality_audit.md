Issue	Raw rows affected	Fix	Rows before	Rows after
Mixed timestamps	102,224	Convert UTC to IST	340,249	340,249
City inconsistencies	Pending SQL verification	Store master mapping	340,249	Pending
Invalid financial values	0	Explicit type conversion	340,249	Pending
Test orders	917	Exclude test records	Pending	Pending
Duplicates	Pending	Investigate repeated IDs	Pending	Pending
Negative refund rows	Pending	Reconcile with original orders	Pending	Pending


Issue	Raw affected rows	Resolution
Mixed UTC and IST	102,224	Converted to IST
Inconsistent city labels	102,359	Store master mapping
Invalid financial types	0	Explicit decimal conversion
Invalid timestamps	0	Validated timestamp conversion
Exact duplicates	1,133	Business-record deduplication
Logical duplicates	Calculate now	Normalized business attributes
Test records	917	Boolean exclusion
Unknown customer records	917	Resolved through test exclusion
Refund records	Pending	Reconcile with delivered orders
Non-delivered orders	Pending	Final status filtering


Issue	Affected rows	Resolution
UTC timestamps	102,224	Convert to IST
Noncanonical city labels	102,359	Store master mapping
Exact duplicates	1,133	Remove repeated records
Additional logical duplicates	2,569	Compare normalized business attributes
Raw test records	917	Boolean flag
Test records after deduplication	900	Exclude
Unknown customers	917 raw	Resolved through test exclusion
Refund transactions	10,005	Aggregate and attach to original order
Cancelled orders	8,661	Exclude from final delivered dataset
Add the sequential row reconciliation table:
Stage	Before	After	Reduction
Normalization	340,249	340,249	0
Deduplication	340,249	336,547	3,702
Test exclusion	336,547	335,647	900
Refund reconciliation and delivered filtering	335,647	316,981*	18,666