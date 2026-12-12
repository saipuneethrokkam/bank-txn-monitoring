**Banking Transaction Monitoring**


**1. Project Overview**
This project processes banking transactions using Python and Pandas.

It performs:
Duplicate transaction removal
Account validation
Suspicious transaction detection
Daily balance calculation
Curated transaction generation
Batch replay and failure recovery


**2. Technologies Used**

Python 3.11

Pandas

CSV files

VS Code


**3. Architecture****
Transaction CSV + Account CSV |

v Deduplication | 

v Account Validation | 

v Curated Transactions |

v Anomaly Detection | 

v Daily Balance Calculation

Replay provides a separate demonstration of restart-safe batch processing.


**4. Project Files**
deduplication.py

validation.py

anomaly_detection.py

balance_calculation.py

curated.py

replay.py


**5. Output Files**
deduplicated_transactions.csv

validated_transactions.csv

invalid_accounts.csv

curated_transactions.csv

anomaly_report.csv

daily_balances.csv

replayed_transactions.csv


**6. Execution Commands**
Run the following commands in order:

py -3.11 deduplication.py

py -3.11 validation.py

py -3.11 curated.py

py -3.11 anomaly_detection.py

py -3.11 balance_calculation.py

py -3.11 replay.py


**7. Failure Recovery Demonstration**
Simulate a failure:

py -3.11 replay.py --fail

Restart processing:

py -3.11 replay.py

The replay script writes to a temporary file and replaces the final output after processing.

This demonstrates basic restart-safe file output.


**8. Performance Notes**
Technology: Python 3.11 and Pandas

Processing Type: Batch Processing

Total Execution Time: 3.049 seconds

Scripts Executed: 5

Performance Observations:

Successfully executed the complete batch pipeline.
Deduplication and validation completed.
Suspicious transactions were identified.
Daily balances were calculated.
Curated transactions were generated.
Advantages:

Simple implementation.
Easy to maintain.
Suitable for small datasets.
Limitations:

Pandas processes data on a single machine.
Large datasets may require more memory.
No distributed or real-time streaming processing.
Future Improvements:

Apache Spark for high-volume transactions.
Kafka for real-time transaction streaming.
Automated scheduling and monitoring.



**9. Conclusion**
The project demonstrates a basic batch-processing solution for banking transaction monitoring.

It identifies duplicates, validates accounts, flags suspicious transactions, calculates daily balances, and demonstrates safe batch replay.
