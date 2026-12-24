A Python cybersecurity project exploring password security, API integration and privacy-conscious data handling.
A command-line application that checks whether passwords have appeared in known data breaches using the Have I Been Pwned Pwned Passwords API.
The application uses SHA-1 hashing and the k-Anonymity model to check passwords without transmitting the original password or its complete hash to the API.

📌 Project Overview - 
Data breaches expose millions of user credentials, making password security an important part of modern cybersecurity.
This project explores how publicly available breach data can be used to identify compromised passwords.
By integrating an external API with Python's hashing capabilities, the application checks passwords against known breached-password records and reports how many times a matching password hash has appeared.
The project focuses on practical Python development, API communication, data processing and fundamental cybersecurity principles.

✨ Key Features - 
Password Breach Detection – Checks passwords against known breached-password records.
SHA-1 Hashing – Converts passwords into hexadecimal hashes before checking.
Privacy Through k-Anonymity – Sends only the first five characters of a password hash to the API.
Local Hash Comparison – Compares the remaining hash characters locally.
Breach Frequency Reporting – Returns the number of times a matching password hash appears in the database.
Multiple Password Support – Allows multiple passwords to be checked in a single execution.
Error Handling – Detects unsuccessful API responses and handles unexpected errors.

🛠️ Technologies & Tools - 
Python 3
Core application development
Requests
HTTP requests and API communication
Hashlib
SHA-1 hashing
Sys
Command-line argument handling
Have I Been Pwned API
Breached-password data source
REST API
External service integration

⚙️ How It Works
1. Password Input
The user supplies one or more passwords through command-line arguments.

3. Password Hashing
Each password is converted into a SHA-1 hexadecimal hash using Python's built-in hashlib library.

4. Hash Separation
The generated hash is divided into two components:
Prefix: The first five characters.
Suffix: The remaining characters.

4. API Communication
The first five characters are sent to the Have I Been Pwned API through an HTTP GET request.

5. Local Hash Comparison
The API returns matching hash suffixes. The application compares these against the locally generated suffix.

6. Results & Reporting
If a matching hash is found, the application displays the number of times it appears in known breaches. Otherwise, it reports that no matching record was returned.

🔒 Privacy & Security - 
An important aspect of this project is its implementation of the k-Anonymity model.
Instead of transmitting the complete password hash, the application sends only its first five characters to the API.
The remaining hash characters are compared locally against the API response.
This approach reduces the amount of information shared with the external service.
Security considerations:
Original passwords are not transmitted to the API.
Complete password hashes are not transmitted to the API.
SHA-1 is used for compatibility with the Have I Been Pwned API, not as a secure password-storage mechanism.
The command-line implementation may expose passwords through terminal history or process listings. Use test passwords rather than real credentials.
