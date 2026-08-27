------
name: fetch-ticket
description: Use this skill when you need to write code in order to fetch a ticket from a ticketing system. This skill can be used to retrieve ticket details, status, and other relevant information based on the provided ticket ID or other identifiers.
------
Goal: The goal of the fetch-ticket skill is to enable users to programmatically retrieve information about a specific ticket from a ticketing system. This includes fetching details such as ticket ID, status, priority, assigned personnel, and any other relevant metadata associated with the ticket. The skill should be able to handle various ticketing systems and provide a standardized way to access ticket information based on user input.

Rules:
1. Input Parameters: The skill should accept input parameters such as ticket ID, ticketing system type, and any necessary authentication credentials (e.g., API keys, tokens).
2. Output Format: The skill should return ticket information in a structured format (e.g., JSON or XML) that includes all relevant details about the ticket.
3. Error Handling: The skill should handle errors gracefully, providing meaningful error messages in case of invalid input, authentication failures, or issues with the ticketing system.
4. Security: The skill should ensure that sensitive information, such as authentication credentials, is handled securely and not exposed in logs or error messages. It should also comply with best practices for secure API interactions.

