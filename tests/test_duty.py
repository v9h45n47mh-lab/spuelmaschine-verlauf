"""Exercise parent authorization and duty changes without a running HA server."""
import ast
import asyncio
from pathlib import Path
from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, Mock
from test_repository import Repository
import tempfile

SOURCE = Path(__file__).resolve().parents[1] / 'custom_components/spuelmaschine_verlauf/__init__.py'
class ValidationError(Exception): pass
scope = {'ServiceValidationError': ValidationError, 'DOMAIN':'spuelmaschine_verlauf',
         'CHILDREN': {'Paul','Maximilian'}, 'allows': lambda hass,user,*a,**kw: user.is_active and not user.system_generated and user.granted}
nodes = [n for n in ast.parse(SOURCE.read_text()).body if isinstance(n,ast.AsyncFunctionDef) and n.name=='authorize_duty']
manager = next(n for n in ast.parse(SOURCE.read_text()).body if isinstance(n,ast.ClassDef) and n.name=='Manager')
method = next(n for n in manager.body if isinstance(n,ast.AsyncFunctionDef) and n.name=='set_duty')
exec(compile(ast.Module(body=nodes+[method],type_ignores=[]),str(SOURCE),'exec'),scope)

class DutyAuthorizationTests(IsolatedAsyncioTestCase):
    async def test_only_authenticated_permitted_parents(self):
        for name,active,system,granted,accepted in [
            ('Vera',True,False,True,True),('Manuel Wagner',True,False,True,True),
            ('Paul',True,False,True,False),('Maximilian',True,False,True,False),
            ('Other admin',True,False,True,False),('Vera',True,False,False,False),
            ('Vera',False,False,True,False),('Manuel',True,True,True,False)]:
            user=SimpleNamespace(name=name,is_active=active,system_generated=system,granted=granted)
            hass=SimpleNamespace(auth=SimpleNamespace(async_get_user=AsyncMock(return_value=user)))
            with self.subTest(name=name,granted=granted,active=active):
                if accepted: await scope['authorize_duty'](hass,'authenticated')
                else:
                    with self.assertRaises(ValidationError):await scope['authorize_duty'](hass,'authenticated')
        with self.assertRaises(ValidationError):await scope['authorize_duty'](hass,None)

    async def test_manager_updates_helper_and_open_assignment(self):
        for fail in [False, True]:
            calls=[]
            async def executor(fn,*args): return fn(*args)
            async def service(*args,**kwargs):calls.append((args,kwargs))
            repo=SimpleNamespace(reassign_open=Mock(side_effect=OSError('disk') if fail else None))
            m=SimpleNamespace(lock=asyncio.Lock(),entry=SimpleNamespace(data={'duty':'input_select.duty'}),
              duty=lambda:'Paul',repo=repo,refresh=AsyncMock(),hass=SimpleNamespace(
              states=SimpleNamespace(get=lambda _:SimpleNamespace(attributes={'options':['Paul','Maximilian']})),
              async_add_executor_job=executor,services=SimpleNamespace(async_call=service)))
            if fail:
                with self.assertRaises(ValidationError):await scope['set_duty'](m,'Maximilian','context')
                self.assertEqual(calls[-1][0][2]['option'],'Paul')
                m.refresh.assert_not_awaited()
            else:
                await scope['set_duty'](m,'Maximilian','context')
                self.assertEqual(calls[0][0][2]['option'],'Maximilian')
                self.assertEqual(calls[0][1]['context'],'context')
                repo.reassign_open.assert_called_once_with('Maximilian');m.refresh.assert_awaited_once()
            with self.assertRaises(ValidationError):await scope['set_duty'](m,'Vera','context')

class DutyRepositoryTests(__import__("unittest").TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.repo=Repository(Path(self.tmp.name)/"history.sqlite");self.repo.initialize()
    def tearDown(self):
        self.tmp.cleanup()
    def test_reassignment_only_changes_open_cycle(self):
        old,_=self.repo.record_finished('Paul','old');self.repo.record_emptied(old['id'],'Paul')
        pending,_=self.repo.record_finished('Paul','pending')
        self.repo.reassign_open('Maximilian')
        rows={r['id']:r for r in self.repo.report()['entries']}
        self.assertEqual(rows[old['id']]['assigned_to'],'Paul')
        self.assertEqual(rows[old['id']]['emptied_by'],'Paul')
        self.assertEqual(rows[pending['id']]['assigned_to'],'Maximilian')
        with self.assertRaises(ValueError):self.repo.record_emptied(pending['id'],'Paul')
        self.repo.record_emptied(pending['id'],'Maximilian')
        with self.assertRaises(ValueError):self.repo.reassign_open('Vera')
