FR-001: When a user requests a password reset, the account service shall email a reset link to the registered email address of the user.

Q-001: How many minutes after it is sent does a reset link expire? Proposed: 30 minutes.

Q-002: Is the password-reset rate limit counted per account or per IP address? Proposed: per account.

Q-003: What does the account service do when a password-reset request exceeds the rate limit? Proposed: reject the request and return HTTP status 429.
