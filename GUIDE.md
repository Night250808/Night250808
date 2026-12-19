# Running the examples

Download the repository ZIP, extract it and open a terminal in the extracted folder. Each section works independently. Use fictional data only.

## Python 3.10 or later

No extra packages are needed.

```sh
python3 triage.py
python3 clean.py counts.csv
python3 monitor.py events.csv
python3 evaluate.py replies.json
python3 -B -m unittest
```

- Triage uses cosine similarity on word counts. Scores are similarities, not probabilities.
- The stock example keeps HDMI, flags USB-A for a recount and rejects a negative count.
- Open report.html after running the monitor. Each event contains elapsed seconds, an account and either fail or ok. A flag calls for review and does not establish an intrusion. The sample uses distinct timestamps.
- One of the two fictional replies deliberately fails. Phrase matching cannot check factual accuracy or understand negation.

## C# ticket desk

Use the .NET 10 SDK and sqlite3 command-line tool. Start with a fresh desk.db for this demonstration.

```sh
dotnet run --file Helpdesk.cs -- new "Printer jam"
dotnet run --file Helpdesk.cs -- close 1 "Cleared paper feed"
dotnet run --file Helpdesk.cs -- close 1 "Second attempt"
```

The second attempt should leave the first resolution intact. Run without arguments to list tickets.

## JavaScript with Node.js 24.2 or newer

```sh
node --test checks.mjs
node inventory.mjs HDMI 7
node inventory.mjs HDMI 4
node tasks.mjs
```

The first reservation on a fresh inventory.db leaves three cables. The next order should be rejected. The task service stores data in tasks.db. While it runs, open a second terminal.

```sh
curl -X POST -d "Check till" http://127.0.0.1:8080/tasks
curl http://127.0.0.1:8080/tasks
curl -X PATCH http://127.0.0.1:8080/tasks/1/done
```

Use the returned ID if it differs from 1. Stop with Ctrl+C. The tests call the request handler directly. Keep this prototype local. Before an Azure deployment it would need authentication, access controls and a durable shared database.

## Website

Open index.html locally. Choose Python to see four projects, then All to restore seven. The links open the corresponding source on GitHub.
