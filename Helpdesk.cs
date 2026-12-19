// .NET 10 and the SQLite command-line tool. Run from a trusted working folder.
using System.Diagnostics;
using System.Text;

// Send user text as UTF-8 hex literals so quotes and newlines remain data.
static string Literal(string value) =>
    $"CAST(X'{Convert.ToHexString(Encoding.UTF8.GetBytes(value.Trim()))}' AS TEXT)";

string action = "";
if (args is ["new", var issue] && !string.IsNullOrWhiteSpace(issue))
{
    action = $"INSERT INTO tickets(issue) VALUES ({Literal(issue)});";
}
else if (args is ["close", var number, var note] && int.TryParse(number, out int id)
         && id > 0 && !string.IsNullOrWhiteSpace(note))
{
    action = $"""
        UPDATE tickets SET resolution={Literal(note)}
        WHERE id={id} AND resolution IS NULL;
        SELECT 'No open ticket with that ID' WHERE changes()=0;
        """;
}
else if (args.Length > 0)
{
    Console.Error.WriteLine("Use new <issue> or close <id> <resolution>.");
    return 1;
}

var start = new ProcessStartInfo("sqlite3", "-batch -bail -header -column desk.db")
{
    UseShellExecute = false,
    RedirectStandardInput = true
};
using var db = Process.Start(start) ?? throw new Exception("Install sqlite3 first.");
db.StandardInput.WriteLine($"""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY, issue TEXT NOT NULL, resolution TEXT
    );
    {action}
    SELECT id, issue, COALESCE(resolution, '[open]') AS resolution
    FROM tickets ORDER BY resolution IS NULL DESC, id;
    """);
db.StandardInput.Close();
db.WaitForExit();
return db.ExitCode;
