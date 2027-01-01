"""Alternate local relational execution backend, NOT a commercial GRC product.

The reference backend shares normalized input/evidence gates and the risk
model with Python; it independently expresses the two test predicates in SQL.
It is a cross-check of rule execution, not an independent full assurance
or product comparison.
"""
import sqlite3
from datetime import datetime, timezone
from .core import utc


def microseconds(value):
    if value is None: return None
    delta=utc(value)-datetime(1970,1,1,tzinfo=timezone.utc)
    return delta.days*86400000000+delta.seconds*1000000+delta.microseconds


def sql_rule(rule, rows, scope):
    with sqlite3.connect(":memory:") as db:
        db.row_factory=sqlite3.Row
        db.create_function("utc_microseconds",1,microseconds,deterministic=True)
        if rule=="active_privileged_owner":
            db.executescript("""CREATE TABLE people(employee_id TEXT PRIMARY KEY,status TEXT);
                CREATE TABLE account(id TEXT PRIMARY KEY,employee_id TEXT,enabled INTEGER,privileged INTEGER,kind TEXT);""")
            db.executemany("INSERT INTO people VALUES(:employee_id,:status)",rows["hr"])
            db.executemany("INSERT INTO account VALUES(:id,:employee_id,:enabled,:privileged,:kind)",rows["iam"])
            query="""SELECT a.id AS subject,
                CASE WHEN p.status='active' THEN 'PASS' ELSE 'FAIL' END AS outcome
                FROM account a LEFT JOIN people p ON a.employee_id=p.employee_id
                WHERE a.enabled=1 AND a.privileged=1 AND a.kind='human' ORDER BY a.id"""
            out=[dict(r) for r in db.execute(query)]
        elif rule=="independent_approval":
            db.executescript("""CREATE TABLE change_event(id TEXT PRIMARY KEY,author TEXT,approver TEXT,approved_at TEXT,executed_at TEXT);
                CREATE TABLE exception_record(id TEXT PRIMARY KEY,change_id TEXT,scope TEXT,approved_by TEXT,approved_at TEXT,expires_at TEXT);""")
            db.executemany("INSERT INTO change_event VALUES(:id,:author,:approver,:approved_at,:executed_at)",rows["changes"])
            db.executemany("INSERT INTO exception_record VALUES(:id,:change_id,:scope,:approved_by,:approved_at,:expires_at)",rows["exceptions"])
            query="""SELECT c.id AS subject, CASE
               WHEN c.approver IS NOT NULL AND c.approver<>c.author AND utc_microseconds(c.approved_at)<utc_microseconds(c.executed_at) THEN 'PASS'
               WHEN EXISTS (SELECT 1 FROM exception_record x WHERE x.change_id=c.id AND x.scope=? AND x.approved_by<>c.author
                   AND utc_microseconds(x.approved_at)<utc_microseconds(c.executed_at) AND utc_microseconds(c.executed_at)<utc_microseconds(x.expires_at))
               THEN 'EXCEPTION' ELSE 'FAIL' END AS outcome FROM change_event c ORDER BY c.id"""
            out=[dict(r) for r in db.execute(query,(scope,))]
        else: raise ValueError("Unknown reference rule")
        result=next((s for s in ("FAIL","EXCEPTION","PASS") if any(x["outcome"]==s for x in out)),"UNKNOWN")
        return result,out,"Independent SQL rule over shared validated fixture rows" if out else "No eligible population"
