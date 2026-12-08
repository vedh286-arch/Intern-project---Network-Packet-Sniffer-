\# Network Packet Sniffer with Alert System



\## 1. Project Overview



The \*\*Network Packet Sniffer with Alert System\*\* is a Python-based cybersecurity project that captures network packets, analyzes basic packet information, stores the captured data in an SQLite database, and detects suspicious traffic patterns.



The system can identify possible \*\*port scanning\*\* and \*\*traffic flooding\*\* based on configurable thresholds. When a threshold is reached, the system generates an alert and stores it in an alert log file.



The project was developed as a practical cybersecurity internship project to demonstrate network monitoring, packet analysis, database logging, and basic anomaly detection.



\---



\## 2. Objectives



\- Capture live network packets.

\- Extract important packet information such as IP addresses, ports, protocols, packet length, and TCP flags.

\- Store captured packet information in an SQLite database.

\- Detect possible port scanning activity.

\- Detect possible traffic flooding.

\- Generate and store security alerts.

\- Display a network traffic summary using a chart.



\---



\## 3. Technologies Used



\- \*\*Python 3.11\*\*

\- \*\*Scapy\*\* – packet capture and packet analysis

\- \*\*SQLite\*\* – packet data storage

\- \*\*Matplotlib\*\* – traffic visualization

\- \*\*Windows 11\*\*

\- \*\*Command Prompt\*\*



\---



\## 4. Project Features



\### Packet Capture



The system captures packets from the selected Wi-Fi network interface using Scapy.



For each IP packet, the system extracts:



\- Source IP address

\- Destination IP address

\- Protocol

\- Source port

\- Destination port

\- Packet length

\- TCP flags



\### SQLite Database



Captured packet information is stored in `packets.db`.



The database contains the following fields:



| Field | Description |

|---|---|

| id | Unique packet record ID |

| source\_ip | Source IP address |

| destination\_ip | Destination IP address |

| protocol | TCP, UDP, or IP protocol number |

| source\_port | Source port |

| destination\_port | Destination port |

| packet\_length | Packet size |

| tcp\_flags | TCP flags when applicable |



\### Port Scan Detection



The system tracks destination ports contacted by each source IP.



If a source IP contacts \*\*10 or more unique destination ports\*\*, the system generates a:



`Possible Port Scan`



alert.



This threshold-based method is a basic anomaly detection mechanism and does not prove that an actual attack has occurred.



\### Traffic Flood Detection



The system counts packets received from each source IP.



If a source IP reaches \*\*50 packets\*\* during the capture session, the system generates a:



`Possible Traffic Flood`



alert.



This is a simple threshold-based detection mechanism and should not be considered a complete DDoS detection system.



\### Alert Logging



Detected events are recorded in:



`alerts.log`



Each alert contains:



\- Timestamp

\- Alert type

\- Source IP

\- Detection details



\### Traffic Visualization



The project uses Matplotlib to generate:



`traffic\_summary.png`



The chart displays the number of packets observed for each protocol.



\---



\## 5. Project Workflow



```text

Network Traffic

&#x20;     |

&#x20;     v

&#x20;  Scapy

&#x20;     |

&#x20;     v

Packet Capture

&#x20;     |

&#x20;     v

Packet Processing

&#x20;     |

&#x20;     +------------------+

&#x20;     |                  |

&#x20;     v                  v

SQLite Database      Anomaly Detection

&#x20;     |                  |

&#x20;     |          +-------+-------+

&#x20;     |          |               |

&#x20;     |          v               v

&#x20;     |      Port Scan       Traffic Flood

&#x20;     |          |               |

&#x20;     |          +-------+-------+

&#x20;     |                  |

&#x20;     |                  v

&#x20;     |              Alert Log

&#x20;     |

&#x20;     v

Matplotlib

&#x20;     |

&#x20;     v

Traffic Summary Chart

```



\---



\## 6. Files



| File | Purpose |

|---|---|

| `main.py` | Main packet sniffer, database logging, and real-time threshold detection |

| `detector.py` | Port scan detection using stored packet data |

| `flood\_detector.py` | Traffic flood detection using stored packet data |

| `alerts.py` | Alert logging test/helper |

| `visualization.py` | Generates the protocol traffic chart |

| `packets.db` | SQLite packet database |

| `alerts.log` | Security alert log |

| `traffic\_summary.png` | Generated traffic visualization |

| `requirements.txt` | Python package dependencies |

| `main\_backup.py` | Backup of the main program |



\---



\## 7. How to Run



\### Step 1: Install Python



Python 3.11 or a compatible Python version is recommended.



\### Step 2: Install dependencies



```bash

pip install -r requirements.txt

```



\### Step 3: Start the packet sniffer



```bash

python main.py

```



The program captures network traffic for 10 seconds and stores packet information in `packets.db`.



\### Step 4: Run port scan detection



```bash

python detector.py

```



\### Step 5: Run traffic flood detection



```bash

python flood\_detector.py

```



\### Step 6: Generate the traffic visualization



```bash

python visualization.py

```



\---



\## 8. Testing



The detection mechanisms were tested using controlled synthetic records inserted into the local SQLite database.



\### Port Scan Test



A test source IP was associated with 11 different destination ports.



The system correctly generated:



```text

\[ALERT] Possible Port Scan

```



with the detected source IP, number of unique ports, and port list.



\### Traffic Flood Test



A test source IP was associated with 50 packet records.



The system correctly generated:



```text

\[ALERT] Possible Traffic Flood

```



with the detected packet count.



These records were removed from the final database so that the final packet database contains captured network traffic rather than synthetic test records.



\---



\## 9. Final Capture Results



The cleaned SQLite database contains:



\- \*\*Total packets:\*\* 120

\- \*\*TCP packets:\*\* 99

\- \*\*UDP packets:\*\* 21



The final traffic visualization was generated using the cleaned database.



\---



\## 10. Security Concepts Demonstrated



This project demonstrates practical understanding of:



\- Network packet analysis

\- TCP and UDP traffic

\- IP addressing

\- Source and destination ports

\- TCP flags

\- Network monitoring

\- Basic anomaly detection

\- Port scan detection

\- Traffic flood detection

\- Security alert logging

\- SQLite database management

\- Network traffic visualization



\---



\## 11. Limitations



\- The system captures traffic only for a configured period.

\- Detection is based on simple thresholds.

\- Threshold-based detection can produce false positives.

\- The current system does not perform deep packet inspection.

\- The system does not identify the exact type of attack with certainty.

\- The current alert mechanism uses a local log file rather than email or SIEM integration.

\- Encrypted application traffic cannot be inspected for its encrypted contents.



\---



\## 12. Future Improvements



Possible improvements include:



\- Real-time graphical dashboard

\- Email or SMS alerts

\- Integration with a SIEM platform

\- More advanced anomaly detection

\- Machine learning-based traffic classification

\- Detection of additional network attacks

\- Configurable detection thresholds

\- Packet filtering and protocol-specific analysis

\- Real-time traffic graphs



\---



\## 13. Conclusion



The Network Packet Sniffer with Alert System successfully demonstrates a basic network monitoring and anomaly detection workflow.



The system captures live packets using Scapy, extracts network information, stores the data in SQLite, analyzes traffic for possible port scanning and flooding, generates security alerts, and produces a protocol-based traffic visualization.



The project provides practical experience in network security, packet analysis, Python programming, database management, and basic intrusion detection concepts.

