import test from 'node:test';
import assert from 'node:assert/strict';
import { TaskBoard, TaskBoardError } from '../src/task-service.mjs';

test('crea un WorkPackage en el carril planned', () => {
  const board = new TaskBoard();
  const wp = board.createWorkPackage({ title: 'Definir contrato API', assignee: 'Ana' });
  assert.equal(wp.id, 'WP01');
  assert.equal(wp.lane, 'planned');
  assert.equal(wp.assignee, 'Ana');
});

test('mueve un WorkPackage hasta done y bloquea movimientos posteriores', () => {
  const board = new TaskBoard();
  const wp = board.createWorkPackage({ title: 'Implementar parser' });
  board.moveLane(wp.id, 'in_progress');
  board.moveLane(wp.id, 'for_review');
  const done = board.moveLane(wp.id, 'done');
  assert.equal(done.lane, 'done');

  assert.throws(
    () => board.moveLane(wp.id, 'in_progress'),
    (err) => err instanceof TaskBoardError && err.code === 'ALREADY_DONE',
  );
});
