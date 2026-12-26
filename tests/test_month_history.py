"""Complete local calendar months, rollover, and NFC compatibility."""
import ast
import asyncio
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock
from test_repository import Repository

COMPONENT=Path(__file__).parents[1]/'custom_components/spuelmaschine_verlauf'

class MonthHistoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=TemporaryDirectory();self.repo=Repository(Path(self.tmp.name)/'history.sqlite');self.repo.initialize()
    def tearDown(self):self.tmp.cleanup()
    def add(self, ident, stamp, *, finished=None, status='erledigt', person='Paul'):
        with self.repo.connect() as db:
            db.execute('INSERT INTO cycles (id,finished_at,assigned_to,status,emptied_at,emptied_by) VALUES (?,?,?,?,?,?)',
                (ident,finished or stamp,'Paul',status,stamp if status=='erledigt' else None,person if status!='offen' else None))
    def report(self, now='2027-01-15T12:00:00+00:00', zone='Europe/Berlin'):
        return self.repo.dashboard_report(zone,datetime.fromisoformat(now))
    def test_all_entries_beyond_thirty_each_month_and_all_time_statistics(self):
        for month,count in [('2027-01',41),('2026-12',48),('2026-11',8)]:
            for i in range(count):self.add(f'{month}-{i}',f'{month}-{i%28+1:02d}T12:00:00+00:00')
        result=self.report()
        self.assertEqual(result['history_months'],['2027-01','2026-12'])
        self.assertEqual(len(result['entries']),89)
        self.assertEqual(result['total'],97)
        self.assertEqual(sum(m['total'] for m in result['statistics']),97)
        self.assertEqual(len(self.repo.report(30)['entries']),30,'Manual pagination remains available')
    def test_month_uses_emptying_date_with_local_timezone(self):
        self.add('include','2026-11-30T23:30:00+00:00',finished='2026-11-29T12:00:00+00:00')
        self.add('exclude','2026-11-30T22:30:00+00:00')
        self.add('next','2027-01-31T23:30:00+00:00')
        self.assertEqual([r['id'] for r in self.report()['entries']],['include'])
        self.assertEqual(self.report()['entries'][0]['history_month'],'2026-12')
        self.assertEqual([r['id'] for r in self.report(zone='UTC')['entries']],['next'])
    def test_open_older_cycle_stays_usable_for_nfc(self):
        self.add('old-open','2026-10-12T12:00:00+00:00',status='offen')
        result=self.report();self.assertEqual(result['open_id'],'old-open')
        self.assertEqual(result['entries'][0]['assigned_to'],'Paul')
        self.repo.record_emptied('old-open','Paul')
        self.assertIsNone(self.report()['open_id'])
    def test_assumed_parent_entry_uses_finish_month(self):
        self.add('assumed','2026-12-01T10:00:00+00:00',status='nicht_bestaetigt',person='Vera/Manuel')
        row=self.report()['entries'][0]
        self.assertIsNone(row['emptied_at']);self.assertEqual(row['emptied_by'],'Vera/Manuel')
    def test_rollover_at_local_midnight_with_year_change(self):
        self.add('nov','2026-11-10T12:00:00+00:00');self.add('dec','2026-12-10T12:00:00+00:00')
        before=self.report('2026-12-31T22:59:59+00:00')
        after=self.report('2026-12-31T23:00:00+00:00')
        self.assertEqual(before['history_months'],['2026-12','2026-11'])
        self.assertEqual(len(before['entries']),2)
        self.assertEqual(after['history_months'],['2027-01','2026-12'])
        self.assertEqual([r['id'] for r in after['entries']],['dec'])
    def test_february_and_leap_day(self):
        self.add('leap','2028-02-29T12:00:00+00:00');self.add('jan','2028-01-31T12:00:00+00:00')
        self.assertEqual(len(self.report('2028-03-01T12:00:00+00:00')['entries']),1)

class RefreshTests(unittest.IsolatedAsyncioTestCase):
    async def test_month_change_refreshes_even_without_dishwasher_event(self):
        cls=next(n for n in ast.parse((COMPONENT/'__init__.py').read_text()).body if isinstance(n,ast.ClassDef) and n.name=='Manager')
        method=next(n for n in cls.body if isinstance(n,ast.AsyncFunctionDef) and n.name=='tick')
        scope={};exec(compile(ast.Module(body=[method],type_ignores=[]),'tick','exec'),scope)
        current=['2026-12'];m=SimpleNamespace(lock=asyncio.Lock(),snapshot={'history_months':['2026-12','2026-11']},history_month=lambda:current[0])
        async def refresh():m.snapshot={'history_months':['2027-01','2026-12']}
        m.refresh=AsyncMock(side_effect=refresh)
        await scope['tick'](m);m.refresh.assert_not_awaited()
        current[0]='2027-01';await scope['tick'](m);m.refresh.assert_awaited_once()
        await scope['tick'](m);m.refresh.assert_awaited_once()

class SensorWindowTests(unittest.TestCase):
    def test_sensor_exposes_all_rows_and_months_without_count_cap(self):
        cls=next(n for n in ast.parse((COMPONENT/'sensor.py').read_text()).body if isinstance(n,ast.ClassDef))
        scope={'SensorEntity':object};exec(compile(ast.Module(body=[cls],type_ignores=[]),'sensor','exec'),scope)
        entries=[{'id':i} for i in range(90)]
        sensor=scope['HistorySensor'](SimpleNamespace(snapshot={'total':200,'open_id':None,'entries':entries,'history_months':['2027-01','2026-12']}))
        self.assertEqual(len(sensor.extra_state_attributes['eintraege']),90)
        self.assertEqual(sensor.extra_state_attributes['anzeige_monate'],['2027-01','2026-12'])
        self.assertIsNone(sensor.extra_state_attributes['anzeige_limit'])
        self.assertEqual(sensor.native_value,200)
