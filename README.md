# Muhammad Haider

**Computer Systems Engineering · Royal Holloway, University of London**

Working in retail got me interested in the software behind the counter. What happens when two people try to reserve the last cable? When should a support tool ask a person for help? I’m exploring those questions through small projects in software engineering, cyber security and responsible AI.

## IT on the shop floor

| Project | What to look for | Tools |
| --- | --- | --- |
| [Ticket desk](Helpdesk.cs) | Close a fault once and preserve the original resolution | C# · .NET · SQLite |
| [Support triage](triage.py) | Match a request to similar examples and refer close calls to a person | Python |
| [Stock reservations](inventory.mjs) | Check and reserve stock in one database operation | JavaScript · SQL |
| [Shift handover](tasks.mjs) | Create, list and complete tasks through a local HTTP API | Node.js · SQLite |
| [Stock reconciliation](clean.py) | Send conflicting counts for a recount before importing data | Python · CSV |
| [Sign-in review](monitor.py) | Find successful logins following several failures within five minutes | Python · HTML |
| [AI reply checks](evaluate.py) | Compare saved replies with a checklist and explain failed checks | Python · JSON |
| [Portfolio website](index.html) | Filter these projects by language | HTML · CSS · JavaScript |

**Try the triage example** with `printer jam` and then `printer internet`. The first points to hardware. The second is ambiguous, so the tool requests manual review. The tiny example set makes the decision easy to inspect, but it cannot cover every way a customer might describe a fault.

[Run the projects and tests](GUIDE.md) · [Python tests](test_projects.py) · [JavaScript tests](checks.mjs)

These are learning projects with fictional data. Using help from OpenAI Codex to help with errors, documentation and tests with my direction.
